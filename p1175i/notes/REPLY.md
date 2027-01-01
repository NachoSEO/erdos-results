# REPLY.md: the reply layer at η = ℵ_ω, and what a win gives (Tasks 2 and 3)

Written 1 Jan 2027. Labels: **PROVED** (complete proof here), **SKETCH** (argument outlined, steps unchecked),
**HEURISTIC** (plausibility argument), **HOPE**, **OPEN**. Referee record: §6.

Notation: η is a strong limit with cf η = ω, η = sup_n μ_n with μ_n regular and increasing; λ = η⁺; GCH. The
game 𝔊_η, windows J_ba, matches and (M_η) are as in p1175d §7.4 (= p1175full/GAME.md). "Dangerous" means
|J_ba| < η. H is the graph of LABEL.md Theorem 4.4, Φ: H → N_η its Theorem-B rows, and (ψ_a) the coherent
injections of p1175e Lemma 8.2. The *H-realisation rows* are z_a(c, ξ) = ⟨Φ_a(ψ_a(c)), Φ_a(ξ)⟩ (p1175e Lemma 8.1).

## 0. Summary

- The reduction "Row wins ⇒ killer of η⁺" needs **five** inputs, not the four of p1175d §7.4. The fifth is new:
  at singular η there are λ requests per step (η^{<η} = λ), so [Elc26] §4 breaks as written (§2, U5). It is
  repaired by a window-commitment condition (W), which holds for the H-realisation rows (Lemma 2.2, PROVED in the
  second session).
- Of the four listed inputs: U1 contains one sentence that is false at cofinality ω, and it is repairable (PROVED
  relative to [Elc26] §1 in the second session).
  U2 and U3 appear to go through (SKETCH; U3 with phases, no ♦). U4 is unchanged.
- **The reply layer itself is open.** At a regular width, [Elc26] gets the replies for free from the
  Engelking–Karłowicz code in the proof of (M). The fixed-row analogue of that step fails for **every** row family
  that wins the label layer at a singular strong limit η of cofinality ω (GCH), even with 2-valued replies
  (Corollary 3.4, PROVED). So, at η, the reply layer is not obtained from χ = η⁺ by the [Elc26] code step. An exact
  criterion (Lemma 3.1) and a level-counting bound (Lemma 3.5) say what
  Row would need.
- Task 3 is in §5.
- **Second session.**
  - (W) for the H-realisation rows is now PROVED (Lemma 2.2), and the U1 repair is PROVED relative to [Elc26] §1.
  - "Capturing the replies with the labels" statically is impossible (§3A). Refining colours by reply patterns on a
    shared committed family of ≤ η small sets would do it (Lemma Q.1), but that hypothesis contradicts χ(H) > η for
    every row family (Lemma Q.3, PROVED). The per-row commitment 𝒲_b of (W) (Lemma 2.2) is consistent, but it does
    not give Q.1's hypothesis. No model-side capture layer is known to absorb the shortfall. (Q3*) stays
    open. The closure question is in KC.md.
- **Third session (§3B; KC §5A).** After OPP.md (Theorem M, Corollary M.1), winning the sparse label game 𝔖^υ for
  every υ is *necessary* for Row (not known to be sufficient; GUESS Remark 3.6).
  - Reading σ gives nothing at a single step (§3B.1, as in GUESS Lemma 3.1).
  - The required index shift is one cardinal. Its exact form for Theorem-B rows is Proposition W: a level-(n+1)
    H-edge has agreement ≤ ℵ_n (so a nonempty window ≤ ℵ_n) iff its n-heights are eventually separated by the
    block-(n+1) colourings.
  - Row wins 𝔖^{0,T} if (UC) holds (Theorem U). (UC) is GUESS's unbalanced capture UCP, specialised to the
    H-realisation rows, and a window system in the sense of PCF.md. It is a capture statement at the block's own
    coordinate. Lemma Γ (PROVED) and the self-witnessing obstruction (SKETCH) suggest why no known capture gives it
    (HEURISTIC).
  - The ρ̄-trace property fails for the generic □ (KC K.12).
- **Fourth session (§3C).** The rows are fixed: the π-rows of GUESS 8.6 with OPP3 F4's anti-tags. This is the form
  the audit requires. No σ-reading is used.
  - (W) for these rows is PROVED in covering and count form (Lemma 3C.1). This settles AUDIT item 8.
  - Arms whose ladder extends w_ν (w_ν ⊴ x), or more generally satisfy w_ν ⪯ x, read the old layer through the top's
    ρ-data. So they have no accidental old-layer points (Cor 3C.2′, PROVED).
  - Under interval killing, every arm's window lies in W′(ν). This set has size ℵ_m, is fixed at stage ν and does
    not depend on the arm (Lemma 3C.3, PROVED).
  - ◇ on the task stages (from GCH by [Sh922]) reduces ⊩ (RL^π) to a liveness statement (LIVE) (Theorem 3C.4).
    This is PROVED modulo (Stat), (Sp) and GUESS 8.8, and it also holds with GUESS 8.17B's late θ* (§3C.7 (a)).
  - The uniform π-coding refutes (LIVE) in its full-domain form (Prop 3C.5 (b), PROVED). This is GUESS 8.14 (b)
    without the fixed-T restriction.
  - A Fodor count shows that late θ* needs a non-climbing (pinned) window bound (§3C.7 (c), PROVED).
  - Two things remain OPEN: window-LIVE, and the ⪯-capture, that is, stabilising along limits. [Fifth session: the
    ⪯-capture is REFUTED (§3D.2), and window-LIVE is replaced by LIVE^ex for ordinary arms (§3D.3).]
  - OPP4's crux E5 (§3C.8). A uniform parity rule removes its counting conflict (PROVED). Pinning shows that
    (RL^π) implies that Row wins the A-game on the rows' agreement sets (PROVED: fold the first component at c = 0).
    For π-readers the A-game is GUESS 8.14 (b).
- **Fifth session (§3D).** The ⊴-stabilisation inside the fusion (3C.8 (c)) is **refuted**, not proved.
  - An ℵ_2-valued label ℓ, read off ρ, the heights and C⃗, compares the min-C of a vertex's height with the heights
    along its T_1-chain. No same-label arm x with w_ν ⪯ x (ν > ζ*, with ζ* countable) is H-adjacent to the top
    (Prop 3D.2, PROVED for the L[K] fusions; refereed).
  - Reason: the top's min C_{χ(i)} is SCP's first point, below the heights of the early fusion nodes. An arm that
    shares the top's T_1-chain inherits the comparison point, and H-adjacency forces its min-C to be late.
  - Consequences: every matching arm splits from the top in T_1 below a countable stage, so its old layer is
    incoherent at ℵ_1 or more points. 3C.7 (d)'s ⪯-target also falls (with OPP5 Prop S).
  - Positive: ◇ can guess the top's whole row on W′(ν). This gives an exact-window reduction for ordinary arms, with
    no ⊴ (Theorem 3D.3).
  - What remains for ⊩ (RL^π) is more than 8.14 (b)'s π-reading replies: (Sp), parity-cone liveness, and the
    pattern transfer for all replies on A (§3D.5).
- **Sixth session (§3E).** The Row-side items (R0) and (R1.2) of 3D.5.
  - (R0) is discharged.
    - (Stat) is PROVED by a Solovay-partition bookkeeping (3E.1).
    - (Sp) is PROVED by a spacing club, which gives [O3] F4 in full (3E.2).
    - Both transfer to W_η[P^η × R^η]. The B_0 internals that 3D.2 used are supplied by [TOWER] 4.3's proof, so 3D.2
      also holds in 𝔻4 (3E.3).
  - (R1.2) is reduced.
    - The ℵ_1-point incoherence that 3D.2 forces must be cleaned (3E.4 (a)), and F4 cannot clean it, since it is
      shared. Level tags ⟨F_a(c), lev(c, a)⟩ clean it for free: no parity, no cone property (3E.4 (c)).
    - Top-side cleaning of shared points works iff a cone property holds (Lemma 3E.4′).
    - In 𝔻4 with Z_m = H_m, E-tags make blocks m and m + 1 absolute pull-back zones (3E.5 (a)).
  - **(Clean_m) for [G] Theorem 8.24H (3E.8; after the scope change).**
    - Row's fixed rows get κ̂-tags: each copy value and each first component also carries the vertex's own row at
      the absolute coordinate κ̂(ξ) = (block lev + 1, position ht_lev(ξ)).
    - Then 8.24H holds with (Clean_m) weakened to (Clean^κ_m) (Theorem 3E.8E; one row family serves every m).
      (Clean^κ_m) forbids only the *critical* points: level exactly m + 1 for both vertices, with differing reads.
    - For arms in the <_m-cone of a limit stage node, the critical points are private, and the top's anti-tags
      kill them (3E.8G).
    - The private kill is PROVED in 𝔻4 (Theorem 3E.11D, with R-anti-tags τ in R^{η,τ} and the top rule (IK^κ)). So
      (Cap^{joint}_{<m}) implies (Clean^{κ,joint}), and hence a Row win by 8.24H* (3E.11E). FABLE14's J5 and J7 are
      answered in 3E.10.
    - §3F: FABLE15's (In3) is PROVED at limit stages. [FR] 5.4's capture runs inside ⊑_m from a ⊑_m-stable t*.
      Only at successor stages is the bound y* <_m w_ν unavailable, and limit-stage bookkeeping avoids them. (In1)
      is Lemma 8.8 at level m − 1 (3F.3).
    - In [G] 8.25.3's terms: (Clean^{joint}) may be replaced by (Clean^{κ,joint}) (3E.8H). The ℵ_1 points that
      3D.2′ (c) forces no longer count.
    - Missing: (Cap^{joint}_{<m}), capture in the <_m-cone. It is beyond Lemma 8.8's single chain, since
      |pred_m(z)| ≤ ℵ_m. [F15] L1's diagonal system is a candidate route. Its inputs (In1) and (In3) are PROVED
      here (§3F), and (In2) and L1's core are with p1175adg and p1175guess. The alternative is (Res^{joint}), Row-side
      avoidance at the shared critical set (3E.11E (b)). Both are OPEN.
  - [F13] I6 works exactly where an intrinsic reading exists, and there it needs no shift (3E.6).
  - **§3G (fixed points; seventh session).** [G] 8.24H / 8.24H* do not cover fixed points as written.
    - At a fixed point the windowed rows shift positions in P_{m+1} for every limit-stage arm in the <_m-cone
      (Prop 3G.1, PROVED), so 3E.8D (a) fails verbatim, and the level tag is not ω-valued ([F16] G2).
    - Cofinality ω: with a star set I of order type ω and window starts raised above it, every block above m + 1
      is aligned, and (IK) kills the whole tail of P_{m+1} (Theorem 3G.4, PROVED). Nodes need no κ̂ and no level
      tag; first coordinates need the ω-valued I-tag. So G2 is solved there, and (Cap^{sel}) at η ⟹ Row win ⟹
      LH^0(η) (Cor 3G.5; implications PROVED, scope items in 3G.6).
    - Cofinality > ω: two residues are OPEN, first coordinates and full blocks of uncountable cofinality (3G.7).
  - **§3H (fixed points of cofinality ω; eighth session).** (Cap^{sel}) holds at every fixed point η of cofinality
    ω in 𝔻4 over L⁻ (Prop 3H.5): [G] 8.26A–D port level by level, with (In1) = Lemma 8.8 at m − 1, (In2) = [ADG]
    13.1–13.2 at the ordinal level m, (M1)–(M4) from [EH] 2F, and the staircase run over all of J.
    - So Row wins 𝔊^{T,W}_η with the fixed moves of 3G.2 in W_η[P^η × R^{η,τ}] (Theorem 3H.6), and **LH^0(η)**
      holds for either fixed-point slot of [T] 2.2 (Cor 3H.7). These are PROVED modulo refereed inputs (3H.8),
      with the port itself refereed by referee I.
    - The 8.24F count (EHFULL 2F.3′ (d)) does not fail for 3G's design, which is an instance of EHFULL 2F.3″
      (Lemma 3H.1). 3G.6's open rows are closed (3H.9).
    - Still open: fixed points of uncountable cofinality (3G.7), and non-fixed ℵ_δ ≠ ℵ_ω (p1175port).
  - **§3I (one theorem for cofinality ω; ninth session).** Theorem 3I.1: in README's 𝔻4 over L⁻, for every singular
    η of cofinality ω, Row wins 𝔊^{T,W}_η with fixed moves and LH^0(η) holds ([G] §9 at ℵ_ω, [PO] P.9–P.9A at
    non-fixed η, §3H at fixed points). PROVED modulo the three chains' inputs, with [PO]'s S2–S4 at the non-fixed η.
    - The three proofs fit one 𝔻4: rows, tags, windows and star sets are Row's moves in side models, not part of
      𝔻4. The one wording conflict, the non-canonical index set of the slot's R^η, is removed by Lemma 3I.3
      (closing (A) for any index sets).
    - The truncation 𝔻4↾ℵ_{ω_1} (3I.5): "no witness ≤ ℵ_{ω_1} for ℵ_1" is reduced to (T1)–(T5), not yet proved.
  - **§3J (the truncation's chain side, and the V[K] grounds; tenth session).**
    - Theorem 3J.1: at every non-fixed ℵ_δ with ω < δ < ω_1, [PO]'s chain (P.9 with S1–S4) holds over W_{ℵ_δ} of the
      set forcing 𝔻4↾ℵ_{ω_1} over L. This is (T1)_δ + (T2)_δ, the input that [BD] Theorem B′ left open.
    - Proposition 3J.2 is the B.9-type check. The chain uses its ground only through weakened forms of [BD] B′.4's
      δ-interface. Three audit readers found no use outside it.
    - Corollary 3J.3 is the closing (A) at every ℵ_{δ+1}, which is [BD] B′.6; it is cross-checked against Lemma 3I.3.
    - So the chain side of "no witness ≤ ℵ_{ω_1} for ℵ_1" ([BD] Theorem B′ = 3I.5) has no unwritten input.
    - Remark 3J.4: [FR2] D.0's V[K] grounds (i)–(ii) are not needed, neither for the truncation nor for the full
      refutation.
    - Labels: 3J.1 PROVED modulo [PO] P.9's refereed inputs and B′.4; 3J.2 PROVED (a verification); 3J.4 PROVED (a
      dependency check). Referee K: see §6.

## 1. The game variants

- **𝔊^T_η (targets).** At step a Row also names a set T_a ⊆ a. A match (b, a) must also have b ∈ T_a. This is
  harder for Row.
- **𝔊^{T,W}_η (window commitment).** At step b Row also names 𝒲_b ⊆ [D_b]^{<η} with |𝒲_b| ≤ η. Row loses at once if a
  later targeted dangerous pair (b, a) has J_ba ⊄ W for every W ∈ 𝒲_b.

**Remark 1.1 [PROVED, from LABEL.md].** In L[K][G_P] (G_P the generic for RAISING's P, which adds the □_{ℵ_ω} behind
H; this model satisfies GCH and has the cardinals of L), Row wins the label layer of 𝔊^T_η with the H-realisation
rows and T_a = {b < a : {b, a} ∈ H}. Here ψ is built from the same ρ as H. *Proof.* Row plays the H-realisation
rows in the order of λ. Take any labels k_a and any replies that are constant within each row, with value r_a.
χ(H) > η (LABEL Theorem 4.4) applied to a ↦ (k_a, r_a) ∈ η × ω1 gives an H-edge b < a with k_b = k_a and
r_b = r_a. By p1175e Lemma 8.1 its window is contained in (ψ_b⁻¹[A] ∪ Δ) × A, where A = agree(Φ_a, Φ_b), so it is
small. The equal constant replies agree on it, so this is a targeted match. ∎ (H and the row sequence are not in
L[K]; the Transfer Lemma moves only χ(N_η) back to L[K], where p1175e Cor 8.3(a) gives the untargeted version.)

## 2. The reduction and its inputs

**Reduction [SKETCH].** Let V ⊨ GCH. Suppose Row has a winning strategy in 𝔊^{T,W}_η in V, and U1–U4 below hold (U5
is then taken care of by (W)).
Then the η-version of [Elc26] §§1, 3 over V (a ladder graph on λ with tops of cofinality ω and ladders of type η,
then columns for every g: λ → ω1, supports ≤ η, length Λ = λ⁺) gives V[F] with the same cardinals, GCH, and a killer
of λ.
- *Why:* the trial of [Elc26] §§4–5, run in V, plays Opponent against Row's strategy and is never matched. This
  contradicts the strategy being winning.
- *Targets are harmless:* the trial must defeat only the pairs that can be matched.

**The inputs, one by one.**

**U1. Local colouring facts at cofinality ω. Status: one sentence is false; SKETCH that it is repairable.**
- [Elc26] §1 states: "A whole ladder has its colour set witnessed on some proper accumulation prefix since θ > ω is
  regular." This is used only to reduce goodness on ladders to goodness on records.
- At type η it is false [PROVED]. Give t_{μ_m} the odd value 2m + 1 and every other ladder point an even value. Then
  every record (a proper prefix ending at an accumulation point) omits all but finitely many odds, but the ladder
  uses all of them.
- Repair (a): call a table good if it omits infinitely many odds on every record **and every ladder**. Each
  construction gives this directly:
  - the extension step adds finitely many values per test;
  - a test crossing a successor cut meets the old part in a record plus finitely many points;
  - new ladders appear only when a top is appended (their interval colouring has finite image per test) and in the
    trial, where [Elc26] §5 "Limits" checks omission on the final ladder directly;
  - fusion unions never create tests.
- Repair (b): tops now have cofinality ω, so they can lie on the club below a mark. Legality 3 must read "a club
  disjoint from records and tops". The clubs actually used (fusion suprema, fresh blank limits) satisfy this.
- The other steps of §1 (uniqueness of tests at a limit, interval colourings) do not use regularity.

- **Second session: the repair rechecked [PROVED relative to [Elc26] §1].** [Elc26]'s definition of "good" already
  covers every test, ladders included. The false sentence serves only the third local fact ("on a successor segment
  goodness need only be checked on the records"). Restate that fact as "records **and ladders**", and check each use
  of θ's regularity in §1 at type η:
  - *Persistence under end extension.* Let ℓ be a successor and U a test continuing past ℓ. Peel finitely many
    last points off U ∩ ℓ to reach a limit-type part U ∩ η″, or ∅. Then η″ < ℓ is a proper accumulation point of U,
    so rule 2 puts the record U ∩ η″ at η″, inside the old condition. So U ∩ ℓ is an old record plus finitely many
    points, and omission persists. Regularity is not used.
  - *Extension step.* Each test meets at most one exceptional new vertex. If t < t′ were both exceptional on U, then
    p(t′) > sup(U ∩ t′) ≥ t ≥ ℓ_0 > p(t′), by rule 1 and the fact that L_{t′} meets the old part. So the step adds
    finitely many values per test, ladders included, and preserves goodness in the restated sense.
  - *New ladders.* Appending a top (ladder b + i + 1, i < η; records of type i < η at the limits b + i) is followed by
    the extension step. The trial's final ladder is checked directly ([Elc26] §5 "Limits": a column added at step
    m = η′ + n is good on the record before η′, then has finitely many uncontrolled terms, then only evens and 1).
    Fusion appends only blanks and marks, so it creates no tests. Unions stay good, but not by the third local fact,
    which is false at η: a union that is good on every proper prefix of a cofinality-ω ladder can still use every
    odd value. They stay good because every test of the union ends at a point below the length of some earlier
    stage. The fusion suprema are blanks or marks, not tops or records, and the tables cover the full lengths. So
    each test is fully covered by one earlier stage's table, which is good on it.
  - (The claim that new ladders arise only from appended tops and from the trial concerns [Elc26] §§3–5, not §1.)
  - *Interval colourings.* At a cut of cofinality ω with no test ending there, use an ω-sequence, which has no
    intermediate limits. At a cut of uncountable cofinality the point is a mark, never a top, since tops now have
    cofinality ω. With rule 3 read as "a club disjoint from records and tops" (repair (b)), the intermediate cuts
    carry no tests. The uniqueness and cofinal-portion arguments use only rules 1–2.
  - Tops: points of cofinality ω with ladders of type η. Records: cofinal sequences of limit type < η. Blanks at
    cofinality ω, marks at uncountable cofinality. These are the only changes of vocabulary.
  - So U1 holds at η, relative to the rest of [Elc26] §1 (U4).

**U2. Fusion and realising the answers with supports ≤ η. Status: SKETCH, no obstruction found.**
- Limit steps of index < λ have regular cofinality < η, since η is singular. The fusion rule appends a blank (cf ω)
  or a mark (uncountable cf, with the club of earlier fusion suprema). This gives < λ-distributivity.
- Λ-cc holds by the Δ-system lemma for λ⁺ conditions with supports of size ≤ η: it needs λ^η = λ (GCH), and there
  are λ choices of root tables. Name counts: (λ^λ)^ρ = 2^ρ.
- [Elc26] §5 "Realising the answers" is a recursion of length otp(I) < λ with fusion at limits.
- None of these steps uses the regularity of the width.

**U3. Scheduling without ♦. Status: SKETCH, works with phases.**
- At step a, list the targeted dangerous b < a as ⋃_n B_n with |B_n| ≤ μ_n and |T_b| ≤ μ_n for b ∈ B_n, where
  T_b = {ξ ∈ S_{<b} : j(ξ) ∈ J_ba} as in [Elc26] §5. Put V_n = (the n-th piece of an enumeration of S_{<a}) ∪
  ⋃_{m≤n} ⋃_{b∈B_m} T_b, so V_n is increasing, |V_n| ≤ μ_n and ⋃_n V_n = S_{<a}. All of this is known at step a.
- The ladder of the new top is split into phases n < ω of length μ_n⁺. During phase n the visible set is exactly
  V_n. Phase n selects once each pair (σ, b) with σ: V_n → ω1, b ∈ B_n and σ↾T_b = u_b↾J_ba (transported). There
  are ω1^{μ_n}·μ_n = μ_n⁺ such pairs (GCH), and ≤ μ_n⁺ < η histories are alive at any step.
- Every full history v and every eligible b meet at the phase-n step that selects (v↾V_n, b). The ladder has type
  Σ_n μ_n⁺ = η.
- The copying rule ("copy s below the first stage with a different visible guess") and the dependency invariant
  are unchanged.
- Why [Elc26] needed ♦: at a regular θ there would be θ phases of length θ, which does not fit a ladder of type θ.
  At cofinality ω there are only ω phases, each of length < η.

**U4. [Elc26]'s Theorem B itself. Status: unchanged.** It is third-party, with one blind AI review that found no
error. Not re-checked here.

**U5 (new). The number of requests. Status: as written it FAILS [PROVED]; the repair is a SKETCH.**
- In [Elc26] §4 a request at step a is (k, J, w) with J ∈ [D_a]^{<θ}, and all requests are processed in θ slots. At η
  with GCH there are η^{<η} ≥ η^ω = λ of them (König, cf η = ω).
- So §4 as written does not go through: each negative request adds fresh indices (so S_a, which must inject into
  {a} × η, can have size λ), and γ_a must exceed λ many bounds.
- **Lemma 2.1 [PROVED]. Positivity is downward closed in J** (at the same slot, i.e. the same r and E). Let J ⊆ J′
  and w = w′↾J. Every witness of (W) for
  (k, J′, w′) is a witness for (k, J, w), so B(k, J′, w′, E) ⊆ B(k, J, w, E) for every partial row E. If (k, J, w) is
  negative, witnessed by d, s and δ, then the same d, s and δ make (k, J′, w′) negative. The robust form in the
  second bullet of [Elc26] §4 ("below any extension one can force a witness …") passes from J′ to J in the same way. ∎
- *Repair [SKETCH].* Process only the requests (k, W, w) with W ∈ 𝒲_a and w: W → ω1. There are η·η·2^{<η} = η of
  them. Lemma 2.1 then gives positivity for every J ⊆ W, and (W) guarantees that every future targeted window is such
  a J. Rows must be transported into E* = {4, 6, 8, …} as in [Elc26] §2, so that e_a avoids {0, 2}, 1 and the odd
  values. This is why 𝔊^{T,W}_η, not 𝔊_η, is the game the repaired reduction uses.
- **(W) for the H-realisation rows.** Upgraded to PROVED in the second session: Lemma 2.2 below.

**Lemma 2.2 ((W) for the H-realisation rows) [PROVED modulo SINGULAR Theorem B and p1175e Lemmas 8.1–8.2, all
refereed].** Let Row play z_a(c, ξ) = ⟨Φ_a(ψ_a(c)), Φ_a(ξ)⟩, where Φ is the Theorem-B map of H and ψ is built
from the same ρ (p1175e 8.2). Let the targets be the H-edges. Then for every b the set
𝒲_b = {J_ba : b < a, {b, a} ∈ H} has at most η members, each of size < η. It can be computed at step b, since the
rows are fixed in advance. So Row meets the commitment of 𝔊^{T,W}_η with this 𝒲_b.

*Proof.* Fix an H-edge b < a of level i ≥ 1, write A = agree(Φ_a, Φ_b) and A_j = A ∩ P_j, and
J¹ = {c < b : Φ_a(ψ_a(c)) = Φ_b(ψ_b(c))}. Then J_ba = J¹ × A exactly (p1175e 8.1).
- *Size.* |A| ≤ ℵ_i by Theorem B. |J¹| ≤ |A| + |Δ′| ≤ ℵ_i, where Δ′ is as below. So |J_ba| ≤ ℵ_i < η.
- *A_{≤i}.* It is a subset of P_{≤i}, a set of size ℵ_i: at most 2^{ℵ_i} = ℵ_{i+1} choices.
- *A_j for j > i.* Go through the proof of Theorem B with u = b and v = a. This is legitimate: u <_{j−1} v, and
  {u, v} ∈ H_{j−1}. Let ζ < ω_j.
  - For ζ > h_u, the coordinate ζ is outside A_j.
  - At ζ = h_u there is one undetermined point.
  - For ζ < h_u with ξ = ξ^u_ζ and ρ̄(ξ, u) > ρ̄(u, v), we have ζ ∈ A_j iff ρ̄(ξ, u) ∈ A_{j−1}. This depends only on
    b, ρ̄(b, a) and A_{j−1}.
  - The remaining ζ < h_u have ξ^u_ζ ∈ Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)}. Since ζ ↦ ξ^u_ζ is injective there are
    at most |Inc| ≤ |ρ̄(u, v)| + ℵ0 ≤ ℵ_{i−1} of them (ℵ0 if i = 1), and on them A_j is arbitrary.
  - So, given b, ρ̄(b, a) and A_{j−1}, there are at most 2·2^{ℵ_{i−1}} ≤ ℵ_i choices for A_j (GCH).
- So A is determined by b, the value ρ̄(b, a) < ω_i, A_{≤i} and countably many choices of ≤ ℵ_i each. That gives
  at most ℵ_i · ℵ_{i+1} · ℵ_i^{ℵ0} = ℵ_{i+1} possibilities (cf ℵ_i > ω).
- *J¹ given A.* Put Δ′ = {c < b : ρ(c, b) ≤ ρ(b, a)}. It has size ≤ |ρ(b, a)| + ℵ0 ≤ ℵ_{i−1} by LIT-ρ (a), and it
  contains the disagreement set of ψ_b and ψ_a (p1175e 8.2).
  - For c ∉ Δ′, ψ_a(c) = ψ_b(c) =: y, and c ∈ J¹ iff y ∈ A. So J¹ \ Δ′ is determined by b, ρ(b, a) and A.
  - On Δ′, J¹ is arbitrary: ≤ 2^{ℵ_{i−1}} ≤ ℵ_i choices. With ρ(b, a) < ω_i, J¹ has ≤ ℵ_i choices given A.
- Hence b has at most ℵ_{i+1} level-i windows, and at most Σ_i ℵ_{i+1} = η windows in all.
- The list of all these parameter choices depends only on b. So 𝒲_b, taken as the set of all sets they produce
  that have size ≤ ℵ_i (discard the others), is known at step b. ∎
- The proof uses the inside of Theorem B's proof, (2.5) and GCH in L[K][G_P], not just the statement of Theorem B.
  J_ba = J¹ × A holds by definition; p1175e 8.1 states only the inclusion.
- **Caution.** (W) is a per-row family 𝒲_b. It does not give the shared family of Lemma Q.1 (§3A).

**Not needed on this route.** [Elc26] §1 "The auxiliary graph H" and all of §2 (the forcing R, the covering codes and
the ♦ component) serve only to prove the matrix property (M). In the game route, (M) is replaced by Row's strategy,
which is exactly the open reply layer of §3.

## 3. The reply layer

**Lemma 3.1 (criterion for fixed rows) [PROVED].** Fix rows and targets. The following are equivalent:
- (i) some assignment a ↦ (k_a, u_a) has no targeted match;
- (ii) there are labels k: λ → η and a choice e ↦ j(e) ∈ J_e on the targeted dangerous pairs e = (b, a) with
  k_b = k_a, such that every such J_e is nonempty and, for every coordinate j, the graph E_j = {e : j(e) = j} has
  χ(E_j) ≤ ℵ1.

*Proof.* (i) ⇒ (ii): a same-label targeted dangerous pair with an empty window would be a match. Otherwise pick
j(e) ∈ J_e with u_b(j) ≠ u_a(j); then a ↦ u_a(j) properly colours E_j with ω1 colours. (ii) ⇒ (i): the endpoints of
E_j lie in {a : j ∈ D_a}, since j ∈ D_b ⊆ D_a. Let c_j be a proper ω1-colouring of E_j there, put u_a(j) = c_j(a),
and use 0 elsewhere. Every same-label targeted dangerous pair then differs at j(e) ∈ J_e. ∎

So, in the matrix form, replies are one ℵ1-colouring per coordinate, and each dangerous pair can use only the
coordinates of its window.

**Lemma 3.2 (Engelking–Karłowicz fails at η) [PROVED].** Let X be a set with |X| ≥ η, and g_i: X → 2 for i < η. Then
there are distinct x_m, y_m ∈ X (m < ω) such that no g_i extends p = {x_m ↦ 0, y_m ↦ 1 : m < ω}.

*Proof.*
- Write η = ⋃_m I_m with I_m increasing and |I_m| ≤ μ_m.
- Recursively pick x_m ≠ y_m outside the finitely many earlier points with g_i(x_m) = g_i(y_m) for all i ∈ I_m. This
  is possible because x ↦ ⟨g_i(x)⟩_{i∈I_m} takes ≤ 2^{μ_m} < η values on a set of size ≥ η.
- If g_i ⊇ p, take m with i ∈ I_m. Then 0 = g_i(x_m) = g_i(y_m) = 1, a contradiction. ∎

**Lemma 3.3 (label-layer wins force cofinal windows) [PROVED].** Let fixed rows and targets beat every label-only
Opponent, i.e. every k: λ → η has a same-label targeted dangerous pair. Then for every X ⊆ D_1 with |X| < η, the set
R_X = {a : some targeted dangerous (b, a) has X ⊆ J_ba} has size λ.

*Proof.* Suppose |R_X| ≤ η. Give each a ∈ R_X ∪ {0} its own label, and label every other a ≥ 1 by z_a↾X. This uses
≤ η + |ω^X| = η labels, since η is a strong limit. A same-label targeted dangerous pair (b, a) has a ∉ R_X, and
z_a↾X = z_b↾X. Since X ⊆ D_1 ⊆ D_b, this gives X ⊆ J_ba, so a ∈ R_X, a contradiction. ∎

**Corollary 3.4 (the code route is closed) [PROVED].** Let rows and targets be as in Lemma 3.3, and let
d_a ⊆ D_a (a < λ) contain every targeted dangerous window: J_ba ⊆ d_a ∩ d_b. Then there are replies
u_a: D_a → {0, 1} such that no c: λ → η satisfies "c(a) = c(b) ⇒ u_a↾(d_a ∩ d_b) = u_b↾(d_a ∩ d_b)" for all a, b.

*Proof.*
- Under GCH there are λ pairs (X, σ) with X ∈ [D_1]^ω and σ: X → 2. List them in type λ.
- Assign to the α-th pair a row a_α ∈ R_X that was not used before. This is possible since |R_X| = λ by Lemma 3.3.
  Note X ⊆ J_ba ⊆ d_{a_α}.
- Put u_{a_α}↾X = σ, and 0 everywhere else.
- Given c, the family {u_a↾(d_a ∩ D_1) : c(a) = k} is pairwise compatible, so its union extends to some
  g_k: D_1 → 2. The η functions g_k then extend every countable 2-valued partial function on D_1. This contradicts
  Lemma 3.2 with X = D_1. ∎

*Meaning.* At a regular θ, [Elc26] §2 colours a by (k_a, class, code of u_a↾d_a). The code, with θ^{<θ} = θ, is
exactly such a c, and it turns χ(H) = θ⁺ into (M): **there the reply layer is free.** At every singular strong limit
of cofinality ω (GCH), the fixed-row form of this step is impossible for every row family that wins the label layer, even
with 2-valued replies. In [Elc26]'s forcing the rows are generic and the d_a are domains of conditions; the same
obstruction there is a SKETCH (the decided u_a↾d_a can realise every countable pattern, as in the proof). So (Q3)
is not obtained from Theorem D by [Elc26]'s code step; whether it follows by some other argument is open. (Compare [Elc26] §10, where
replies range over η and Opponent wins outright. Here the replies are small, and only the proof method dies.)

**Lemma 3.5 (windows must be small for their level) [PROVED].** Let Row play the H-realisation rows with
T_a = H-neighbours. Opponent uses ω + 1 labels: a private label for row 0 and the label z_a(0, 0) for a ≥ 1, so that
(0, 0) lies in every same-label window. Suppose every targeted dangerous pair (b, a) with equal labels has
|J_ba| ≥ ℵ_{lev(b, a)}. Then Opponent wins 𝔊^T_η with these labels and the replies below.

*Proof.*
- At step a, the same-label targeted b of level ≤ i lie in pred_i(a), which has size ≤ ℵ_i (Claim 4.0(i)).
- Choose j(b) ∈ J_ba injectively, level by level: levels i = 1, 2, …, and inside level i along an enumeration of
  type ≤ ω_i. Before each choice fewer than ℵ_i points have been used (ℵ_{i−1} at lower levels, fewer than ℵ_i at
  level i), and J_ba has ℵ_i points.
- Put u_a(j(b)) = u_b(j(b)) + 1 and 0 elsewhere. No targeted match occurs at a. ∎

So at each step where Row wins against this Opponent, some same-label targeted window has size < ℵ_{lev}. Theorem B bounds them only by ℵ_{lev}.

**Observation 3.6 (one cardinal short) [SKETCH; the count is a heuristic].** A reply-layer version of LABEL Theorem 4.4 would, in block n of
the diagonal ladder (length ω_{n+1}, edges of level ≥ n+1 by LABEL 4.3(d)), capture the label together with the reply pattern of α on
the future window.
- Level-(n+1) windows can have ℵ_{n+1} points (the block P_{n+1} term of Theorem B), so there are ℵ_{n+2} patterns.
- In an [Elc26]-style trial, at step ν < ω_{n+1} only |ν| ≤ ℵ_n coordinates are visible, so guessing, with or
  without ♦, covers windows of size ≤ ℵ_n only. (In LABEL's own capture the models of block n have size ℵ_{n+1};
  a CS_n-style stabilisation of patterns would need colour sets of size ≤ ℵ_n, i.e. windows ≤ ℵ_{n−1}.)
- The capture is therefore one cardinal short unless the capture edges of level n+1 have windows of size ≤ ℵ_n.
- By Lemma 3.5 Row needs small windows anyway. (Lemma 3.3 does not forbid all windows being < ℵ_lev: a window
  containing a set of size ℵ_m only has level ≥ m.)

**Observation 3.7 (closing the shortfall moves it to the label side) [SKETCH].** Let H′ ⊆ H(G⃗) have u < v adjacent
iff {h_u(j), h_v(j)} ∈ G^{(j)} for every j ≥ max(1, lev(u, v) − 1).
- For ℓ ≥ 2 and ζ < ω_ℓ, H′_ℓ↾L^{ℓ−1}_ζ is countably chromatic: colour v by the LHR colouring of G^{(ℓ−1)}↾ζ at
  h_v(ℓ−1) < ζ. Every H′_ℓ-edge is adjacent at j = ℓ − 1.
- Run Theorem B with these colourings above the height in block ℓ. Then an edge of level ℓ ≥ 2 agrees on
  ≤ ℵ_{ℓ−1} points: the blocks below ℓ have that size, the copy part of block ℓ is bounded by the height (< ω_ℓ),
  the part of block ℓ above the heights is now separated, and Inc has size ≤ ℵ_{ℓ−1}. This is what Observation 3.6
  needs.
- But LABEL Theorem 4.4 does not adapt. An edge {x_ν, α} with ν ∈ B_n then needs adjacency at coordinate n. The
  ladder of χ(n) was finished at stage ω_n and has only ℵ_n points, while block n has ℵ_{n+1} stages. Moving the
  capture one block down moves the same problem one coordinate down.

**Remark 3.8 (a necessary condition for Row) [PROVED: p1175game 2.4].** For a countable closure system C on η, let
N^C ⊆ N_η consist of the pairs whose agreement set is small and C-closed. If χ(N^C) ≤ η for some C, Opponent wins
𝔊_η, and hence 𝔊^T_η and 𝔊^{T,W}_η. The strategy: row 0 gets its own label; for a ≥ 1 the label is a colour of
z_a↾D_1 in a proper η-colouring of N^C, and the reply at (0, ξ) codes z_a on {0} × (C_ξ ∪ {ξ}) (CH).
- So Row needs **(K_C): χ(N^C) > η for every countable C**. With C_ξ = {ξ} this gives χ(N_η) > η.
- As far as we know (K_C) does not follow from Theorem D, and it is open in L[K] and L[K][G_P].
- Finite closures reduce to N_η (p1175game 2.5). So does a single fixed countable set, C_ξ = S ∪ {ξ}: restrict N_η to
  the functions with a fixed value on S.

**(Q3*) What is open, precisely [HOPE either way].** In L[K][G_P], does every assignment (k_a, u_a) have a
targeted match for the H-realisation rows? Equivalently, by Lemma 3.1: for every η-labelling, is there a label class
whose H-edges cannot be distributed along their windows into ℵ1-chromatic coordinate graphs?
- No Opponent win is known in L[K][G_P]. (At ℵ_ω Opponent does win in the Eskew–Hayut model, with labels alone,
  p1175d Cor 8.8.1; that model uses large cardinals and has (K).) The static coding of p1175game 2.4 needs χ(N^C) ≤ η for some countable closure
  system C, and Theorem D says nothing about N^C ⊊ N_η.
- No Row argument is known: Corollary 3.4 closes the code route, and Observation 3.6 shows that the direct capture
  is one cardinal short.
- The first test is (K_C) of Remark 3.8: a "no" for one C kills the route in that model, and a "yes" is necessary for Row.

## 3A. Second session: can an extra capture layer absorb the shortfall? (1 Jan 2027, after 11:05)

The question: instead of changing the rows, strengthen the capture (SCP_ω and LABEL 4.4) so that the diagonal top
α is matched together with its reply pattern. The natural way to "capture the reply with the label" is to refine
the colour by the reply pattern on a committed set shared by both endpoints (Lemma Q.1). **That route is empty**
(Lemmas Q.3, Q.4): its hypothesis contradicts χ(H) > η. By Q.4, edges whose windows lie in a set of size ≤ η form an
η-colourable graph, so the windows of matched edges must range over a family with union of size λ. The per-row (W)
of Lemma 2.2 allows this, and a capture must deal with windows that vary with the edge.
Without that, the model cannot help once windows reach ℵ_lev (Lemma 3.5).

**Lemma Q.1 (committed windows absorb replies) [PROVED, but vacuous by Lemma Q.3].** Fix rows z_a and targets T_a,
and let η be a strong limit (GCH). Let H be a graph on λ with χ(H) > η, whose edges {b < a} satisfy b ∈ T_a and
|J_ba| < η. Let ℱ be a family of at most η sets, each of size < η, and F: λ → ℱ. Suppose that J_ba ⊆ F(a) for every
H-edge {b < a} with F(b) = F(a). Then every assignment a ↦ (k_a, u_a), with k_a < η and u_a: D_a → ω1, has a
targeted match.

*Proof.*
- Put σ_a = u_a↾(F(a) ∩ D_a), and colour a by (k_a, F(a), σ_a).
- For fixed F ∈ ℱ there are at most 2^{|F|}·ω1^{|F|} < η choices of σ_a, since η is a strong limit. So there are
  ≤ η colours in all.
- χ(H) > η gives a monochromatic H-edge {b < a}. Then k_b = k_a, F(b) = F(a) =: F, and σ_b = σ_a. So
  F ∩ D_b = F ∩ D_a, and u_b, u_a agree there.
- By hypothesis J_ba ⊆ F, and J_ba ⊆ D_b. So u_b↾J_ba = u_a↾J_ba.
- With b ∈ T_a and |J_ba| < η, (b, a) is a targeted match. ∎

**Corollary Q.2 [PROVED, vacuous by Lemma Q.3].** If some rows, targets, H and F satisfy the hypothesis of Lemma
Q.1, then χ(N^C) > η for every countable closure system C on η. *Proof.* If χ(N^C) ≤ η, the static coder of Remark
3.8 (p1175game 2.4; it uses CH) leaves every row sequence without a match. ∎

**Lemma Q.3 (shared commitment is impossible) [PROVED].** The hypothesis of Lemma Q.1 is never satisfied: for any
rows, any F: λ → ℱ with |ℱ| ≤ η and |F| < η for F ∈ ℱ, and any graph H on λ such that J_ba ⊆ F(a) for every H-edge
{b < a} with F(b) = F(a), we have χ(H) ≤ η.

*Proof.* (This is IDEAS-FABLE9 A3(b), applied to one F at a time.)
- For each F ∈ ℱ pick j_F ∈ D_1 \ F. This is possible since |D_1| = η > |F|.
- Colour 0 by its own colour and a ≥ 1 by (F(a), z_a(j_{F(a)})). That is at most η·ℵ0 = η colours. Note
  j_F ∈ D_1 ⊆ D_a.
- Let {b < a} be a monochromatic H-edge with b ≥ 1, and F = F(a) = F(b). Then z_b(j_F) = z_a(j_F), so
  j_F ∈ J_ba ⊆ F. This contradicts j_F ∉ F. ∎

**Lemma Q.4 (windows inside a set of size ≤ η) [PROVED; the corrected form of IDEAS-FABLE9 I7, due to the second
referee].** For any rows and any U ⊆ λ × η with |U| ≤ η, the graph Γ_U = {{b < a} : J_ba ⊆ U} is η-colourable.

*Proof.* Since λ is regular and |U| ≤ η, there is c* < λ with U ⊆ c* × η. Give each a ≤ c* its own colour, and
colour a > c* by z_a(c*, 0). If c* < b < a, then (c*, 0) ∈ D_b \ U. So equal colours put (c*, 0) in J_ba, and
J_ba ⊄ U. Edges with b ≤ c* are separated by the private colours. There are ≤ |c*| + ℵ0 ≤ η colours. ∎

Q.3 follows, with U = ⋃ℱ. Lemma 3.3 is a different statement: there, cofinally many windows *contain* a given X.

*Meaning.* "Capture replies by adding patterns on committed sets to the labels" is impossible for every row family,
not only for the H-realisation rows, as soon as the committed sets have union of size ≤ η. A reply capture has to be
dynamic. The window of the captured edge {x, α} must not lie in a set of size ≤ η fixed in advance. This is where
[Elc26]'s trial, with its ladder of guesses, does its work.

**What a model-side capture could add without commitment [SKETCH].**
- In block n of LABEL's diagonal ladder, the capture edges {x_ν, α} have level n + 1. Their windows J¹ × A can have
  ℵ_{n+1} points, coming from the free block P_{n+1} of Theorem B. The union of the block-n windows also has size
  ℵ_{n+1}, so α's reply pattern on it is one of ℵ_{n+2} values.
- LABEL's capture stabilises a set of colours along ω_{n+1}-chains of models. That works for ≤ ℵ_n colours, the
  level-n colours. A decreasing ω_{n+1}-sequence of sets of ℵ_{n+2} patterns need not stabilise, and guessing
  (♦ on the models) does not create stabilisation. So a stronger SCP by itself is two cardinals short on the crude
  count, or one if Observation 3.7's graph is used.
- And if every same-label targeted window has size ≥ ℵ_lev, Opponent wins in every model (Lemma 3.5). The
  shortfall is therefore a property of the rows (the sizes and sharing of windows), not of the model.
- **Answer to (2):** no extra capture layer in the model is known to absorb the shortfall. The static way of
  "capturing replies with labels", refining colours by patterns on shared committed sets, is impossible for every
  row family (Lemmas Q.3, Q.4). A dynamic capture would have to handle windows whose union has size λ (Q.4), with
  ℵ_{n+2} patterns against the ℵ_n-capacity of block n. (Q3*) stays open.

**Check of IDEAS-FABLE9 (p1175ideas, unrefereed), as it bears on this route (second session).**
- **B1 HOLDS [PROVED, elementary].** If predecessors x < α with label k realise every pair (w↾J_xα, i) on windows
  J_xα ⊆ T ∪ {j}, then every answer of α **with label k** is matched. It needs a capture that supplies |T|⁺·ℵ1 such
  predecessors (GCH: ω1^{|T|} = |T|⁺), and the window must be exact.
  - If α ↦ T_α ∪ {j_α} took ≤ η values that Opponent can compute at step α, the colouring
    (T_α ∪ {j_α}, z_α(j′)) of Q.3 would rule out every same-label B1 configuration. B1 escapes only if these sets
    range over λ values, or depend on Opponent's own answer.
  - **Consequence for B1's "(PW_n)" scheme [PROVED].** There the window of a block-n capture edge lies in
    T_k ∪ F ⊆ T_k ∪ W_n, a set of size ≤ ℵ_n read off the common colour k. Refine any level-n colouring by
    z_a(j_0(k)), with j_0(k) ∈ D_1 \ (T_k ∪ W_n). This is still a level-n colouring: ℵ_n·ℵ0 colours.
    - A capture edge {x, α} that is monochromatic for it has j_0(k) ∈ J_xα, so J_xα ⊄ T_k ∪ W_n.
    - So no capture that works against every level-n colouring yields (PW_n) edges. The window must not be
      predictable from the colour.
- **A3(b) HOLDS [PROVED]; I7 HOLDS WITH FIX.** A3(b) is the key step of Lemma Q.3, and it shows that my Lemma Q.1 is
  vacuous. I7's step from one W to ≤ η windows is a gap as written: the η-fold product has λ colours. It is repaired
  by Lemma Q.4.
- **B2 HOLDS [PROVED, elementary].** If level-ℓ edges need G^{(ℓ−2)}-adjacency, the colouring v ↦ (m(v), h_v(m(v)))
  leaves no level-(m+2) edge monochromatic, with ℵ_{m+1} colours per m.
  - So in LABEL's block scheme (level-n colours matched by level-(n+1) edges), adjacency can be demanded only at
    coordinates ≥ lev − 1. This confirms the trade-off of Observation 3.7.
  - B2 is relative to that scheme. It does not bound χ of the graph.
- **B3 (SKETCH there) is consistent with the count above.** I did not re-prove it.
- **I1** ("Opponent has no winning strategy" suffices for the reduction) **holds as a reading of [Elc26] §§4–5**, at
  the SKETCH level of the reduction itself.
  - In §4, the row e_a at step a is read off z_a after z_a is played. The request processing, the trial of §5 and
    the outputs (k_a, u_a) use only V, r_0, the name h, the earlier chain r*_{<a}, the earlier rows and z_a.
  - Fix the choices by a well-order of V. Then this is an Opponent strategy τ ∈ V, and §5 shows that τ is never
    matched, whatever the rows are. So ¬(Q-Opp) in V already contradicts a proper h, with no use of a Row strategy.
  - In 𝔊^{T,W}_η, τ processes the requests (k, W, w) with W ∈ 𝒲_a that Row committed at step a. This is still a
    strategy.
  - It does not remove any necessary condition: static coders are strategies, so (K_C) for every C is still needed
    (Remark 3.8). KC.md no longer relies on Row learning C.
  - Caveats (second referee):
    - τ is total only if U2 holds: lower bounds for r*_{<a} at limits, and for the η-slot recursions.
    - τ's inputs also include T_a, 𝒲_{≤a}, S_{<a}, j and τ's own earlier outputs.
    - τ treats only targeted b. Positivity stored for W ∈ 𝒲_b passes down to J_ba ⊆ W.
    - Row must name 𝒲_0 = {∅}.
    - §2's "Row has a winning strategy" can accordingly be weakened to ¬(Q-Opp).
- **I5** (Kurepa-type blocks) is restricted by KC Lemma K.9. On blocks of size ≥ ℵ2, a family with *pairwise* small
  agreement is countable, so small agreement can hold only along edges.
- **Does this route need rows not built from Theorem B?**
  - [PROVED] For finite-type C, no: Theorem-B rows, recoded by KC Theorem K.2, give (K_C).
  - [HEURISTIC] For (K_{C*}), and for any reply capture, probably yes. Theorem-B rows are not known to give
    countable traces on countable sets (KC §3, SKETCH). The two simple alternatives fail (K.8, K.9). And
    Theorem-B/LHR capture designs are one cardinal short at every depth (B3, SKETCH).
  - So the likely missing ingredient is a Kurepa-type layer on top of the Theorem-B copies: countable traces on
    countable sets, with small agreement only along edges.

## 3B. Third session: the index shift, reading σ, and the Row side of the sparse label game (1 Jan 2027, after 12:12)

Input: ../../p1175h/notes/OPP.md (refereed once). Theorem M: an online labelling that is *sparse* (every step a and every n
have at most ℵ_n same-label dangerous predecessors with window ≤ ℵ_n) wins for Opponent. Corollary M.1: Row must win
the sparse label game 𝔖^υ, for every first-reply rule υ. I use OPP's notation. lev, <_i, h_v, G^{(i)} and the rows Φ
are as in SINGULAR §4 and LABEL §4. The H-realisation rows are REPLY §1 and §2.

### 3B.1 Reading σ (task (3))

- While working on I1 I reached the same criterion as Theorem M: a countable-to-one choice j(b) ∈ J_ba exists as
  soon as the same-label predecessors are sparse. OPP states and proves it with a referee, so I cite it and do not
  repeat it.
- **Answer to (3) [PROVED, by OPP Theorem M and Corollary M.1].** Reading σ does not remove the need to capture all
  patterns.
  - Let σ_M be the explicit strategy of Theorem M: any labelling rule, with replies given by the sparse diagonal. A
    Row play against σ_M is matched only at a step where sparseness fails. This holds even if the play was chosen
    knowing σ_M.
  - So I1 gains nothing at a single step (this is GUESS Lemma 3.1 and Corollary 3.2, refereed). Reading σ helps
    only to steer the play (GUESS Theorem 1.1 proves I1: "Opponent has no winning strategy" suffices).
  - Winning 𝔖^υ for every υ is **necessary** for Row, and not known to be sufficient. Theorem M is one-way, and the
    reply layer adds the "spread replies" condition of GUESS Remark 3.6. (An earlier draft said "exactly"; that was
    wrong.)
  - By OPP Lemma 1.1, "capturing all patterns" at a step is the same as the cylinders [u_b↾J_ba] of the same-label
    predecessors covering the possible replies. Sparseness rules this out at every step.

### 3B.2 The exact window of a level-(n+1) edge, and the index shift (task (2))

Fix n ≥ 1. For θ ≠ θ′ < ω_{n+1}, write **θ ≈_n θ′** if c^{(n)}_ζ(θ) = c^{(n)}_ζ(θ′) for ℵ_{n+1} many
ζ ∈ (max(θ, θ′), ω_{n+1}). Here c^{(n)}_ζ is the countable colouring of G^{(n)}↾ζ used in the upper part of block
P_{n+1}: R_{n+1}(v)(ζ) = 2c^{(n)}_ζ(h_v(n)) for ζ > h_v(n). Let **Γ_n** be the graph on ω_{n+1} whose edges are the
pairs {θ, θ′} with θ ≠ θ′ and not θ ≈_n θ′ (the *eventually separated* pairs). Since c^{(n)}_ζ is proper on
G^{(n)}↾ζ, G^{(n)} ⊆ Γ_n.

**Proposition W (the window of a level-(n+1) edge) [PROVED modulo LIT-ρ (a), (2.5), the proof of Theorem B, and
p1175e Lemmas 8.1 and 8.2].** Let Φ be the
Theorem-B rows of H = H(G⃗), with d^j_ζ(v) = c^{(j−1)}_ζ(h_v(j−1)). Let {x < α} be an H-edge with lev(x, α) = n + 1.
Then |agree(Φx, Φα)| ≤ ℵ_n iff {h_x(n), h_α(n)} ∈ Γ_n. In that case the window of the
H-realisation rows also has |J_{xα}| ≤ ℵ_n.

*Proof.* Put θ = h_x(n) and θ′ = h_α(n).
- Blocks P_j with j ≤ n have size ≤ ℵ_n.
- Block P_{n+1} = ω_{n+1}:
  - For ζ > max(θ, θ′), both values are even, 2c^{(n)}_ζ(θ) and 2c^{(n)}_ζ(θ′). They agree on ≤ ℵ_n such ζ iff
    {θ, θ′} ∈ Γ_n (if θ = θ′ they agree on all ℵ_{n+1} of them).
  - For min < ζ ≤ max, one value is even and the other odd.
  - There are ≤ ℵ_n coordinates ζ ≤ min(θ, θ′) < ω_{n+1}.

  So a_{n+1} ≤ ℵ_n iff {θ, θ′} ∈ Γ_n, and otherwise a_{n+1} = ℵ_{n+1}, which gives the "only if" direction.
- Blocks P_j with j ≥ n + 2. Here x <_{j−1} α, since ρ(x, α) < ω_{n+1} ≤ ω_{j−1}. Theorem B's three ranges apply:
  - above h_α(j−1), d^j_ζ separates, because {x, α} ∈ H_{j−1} (adjacency at the coordinates ≥ lev includes j − 1);
  - in between, parity separates;
  - below, the Inc set has size ≤ |ρ̄(x, α)| + ℵ0 ≤ ℵ_n (as ρ̄ < ω_{n+1}), plus one point, plus a_{j−1} by the
    injectivity of e_x.

  So a_j ≤ ℵ_n + a_{j−1}, and by induction a_j ≤ ℵ_n.
- Sum: |agree| ≤ ℵ_n.
- The window. By p1175e Lemma 8.1 (as in Remark 1.1), J_{xα} ⊆ (ψ_x⁻¹[A] ∪ Δ′) × A. Here A = agree(Φα, Φx),
  ψ_x is injective, and Δ′ = {c < x : ρ(c, x) ≤ ρ(x, α)} has size ≤ |ρ(x, α)| + ℵ0 ≤ ℵ_n (LIT-ρ (a)). ∎

**Corollary W.1 (REPLY Obs 3.7, first two bullets, now PROVED).** For every d ≥ 1, in H^{(d)} (adjacency at all
j ≥ max(1, lev − d); OPP §4) every edge of level ℓ ≥ 2 has |agree| ≤ ℵ_{ℓ−1} and window ≤ ℵ_{ℓ−1}.
*Proof.* H^{(d)} ⊆ H^{(1)} = H′. For ℓ = n + 1, adjacency at coordinate n gives {h_x(n), h_α(n)} ∈ G^{(n)} ⊆ Γ_n, so
Proposition W applies. ∎

**Remark W.2 (depth does not buy a second cardinal) [the bound is PROVED; the failure of better bounds is SKETCH].**
- For d ≥ 2, Theorem B certifies nothing better than ℵ_{ℓ−1}. Adjacency at coordinate j − 1 ≥ ℓ − d does separate
  the upper parts of the blocks P_j with ℓ − d < j ≤ ℓ.
- But on those blocks x and α are <_{j−1}-incomparable. Their copy parts (ζ ≤ min heights, up to ℵ_{j−1}
  coordinates) read R_{j−1} along two different branches. Theorem B's coherence argument says nothing there.
- Controlling them would need a coherence of ρ̄ across incomparable branches. That is a property of the same kind as
  the trace property of KC §5A, which fails for the generic □ (KC Lemma K.12).
- **Answer to (2) [PROVED for the count, SKETCH for the rest].**
  - By OPP Corollary M.1, Row's requirement is κ⁺ same-label targets with windows ≤ κ. That is a shift of one
    cardinal, not two. The two-cardinal count of §3A (ℵ_{n+2} patterns against ℵ_n) mixes that requirement with
    the capacity of LABEL's stabilisation (CS_n).
  - The one-cardinal shift is exactly "block P_{n+1} separated on ℵ_{n+1} level-(n+1) edges at one vertex"
    (Proposition W).
  - A two-level shift (windows ≤ ℵ_{lev−2}) is neither needed nor certified by Theorem-B rows (Remark W.2).
  - No counting obstruction kills the one-level shift. Theorem M permits it, and §3B.3 reduces it to a capture
    statement.

### 3B.3 The Row side of 𝔖: what is needed, exactly

*Framing (after the coordinator's correction and GUESS.md, refereed).*
- Row's aim is "Opponent has no winning strategy in 𝔊^{T,W}_η" (GUESS Theorem 1.1).
- Winning 𝔖^υ for every υ is necessary for it, not sufficient. A sufficient condition for "Opponent has no w.s. in
  𝔖" is the local lemma LL at δ = M ∩ λ (GUESS Proposition 3.3). What is missing there is an unbalanced capture UCP:
  ℵ_{n+1} same-label targeted predecessors of the diagonal top with windows ≤ ℵ_n.
- For fixed rows an Opponent strategy in 𝔖 is just a labelling (GUESS Prop 3.4, proof). So the statement (UC)
  below quantifies over every Opponent strategy in 𝔖^{0,T}. It is UCP for the H-realisation rows, and Proposition W
  turns it into a condition on coordinate n.
- The reply layer beyond 𝔖 (GUESS Remark 3.6) is not addressed here.


**Theorem U (a sufficient condition for Row) [PROVED, given Proposition W and the definition of 𝔖^{υ,T} in OPP
Corollary M.1].** Work in a model of
GCH with H, Φ and the colourings as above (e.g. L[K][G_P]). Suppose:

(UC) for every labelling c: ℵ_{ω+1} → ℵ_ω there are α and n ≥ 1 with more than ℵ_n (that is, ℵ_{n+1}) H-neighbours
x < α such that lev(x, α) = n + 1, c(x) = c(α) and {h_x(n), h_α(n)} ∈ Γ_n.

Then Row wins the targeted sparse label game 𝔖^{0,T}, with the H-realisation rows played in the order of λ and
T_a = H-neighbours.

*Proof.* Row's rows are fixed, so every Opponent strategy produces some labelling c (the step index is read off the
history). Apply (UC) to c. By Proposition W, the ℵ_{n+1} neighbours x have windows ≤ ℵ_n. They are targeted
and have the same label as α. If one of these windows is empty, Row wins by the definition of 𝔖. Otherwise
sparseness fails at step α for this n. ∎

- (UC) is also close to **necessary** for these rows [PROVED, elementary]:
  - at a step α, the H-neighbours of level ≤ n lie in pred_n(α), so there are ≤ ℵ_n of them;
  - a neighbour of level n + 1 with a nonempty window of size ≤ ℵ_n is Γ_n-adjacent at coordinate n. Indeed
    J_{xα} = J¹ × A, so a nonempty window has J¹ ≠ ∅ and size ≥ |A|, and Proposition W applies.

  So a Row win against these rows uses one of three things:
  - (UC)'s configuration;
  - neighbours of level ≥ n + 2 whose agreement is ≤ ℵ_n. These would need separation of the free blocks
    P_{n+1}, …, P_lev, which Theorem B does not certify (Remark W.2);
  - a same-label targeted pair with an empty window (J¹ = ∅). Opponent removes this case by adding z_a(0, 0) to
    the label, with a private label for row 0, as in Lemma 3.5 (referee).
- **Relation to OPP2 Theorem O5 (refereed) [PROVED, immediate from Proposition W].**
  - O5 gives Row's win of 𝔖^{0,T} from the uniform hypothesis (SL_I): for infinitely many i, *every* level-i
    H-edge has window ≤ ℵ_{i−1}. (UC) is the form of it that asks only for the captured arms.
  - By Proposition W, Φ satisfies the agreement form of (SL_{n+1}) (|agree(Φx, Φα)| ≤ ℵ_n on level-(n+1) H-edges,
    the hypothesis of O5's realisation instance) iff v ↦ h_v(n) maps every level-(n+1) H-edge to a Γ_n-edge. That
    implies (SL_{n+1}) for the realisation rows. Conversely, (SL_{n+1}) forces Γ_n-adjacency on every level-(n+1)
    H-edge with a nonempty window.
  - So it fails as soon as some level-(n+1) H-edge with a nonempty window has equal n-heights, because Γ_n is
    irreflexive. (Empty-window edges are a Row win in 𝔖^{0,T} anyway.)
  - So Theorem-B rows reach O5 only through a homomorphism of this kind. OPP2's (AD^G_i) rows (Proposition O6) are
    the alternative that is not built from Theorem B.
- **Relation to PCF.md (p1175pcf, refereed) [PROVED, by comparing definitions].**
  - Put G_n = {b < a : {b, a} ∈ H, lev(b, a) = n + 1, {h_b(n), h_a(n)} ∈ Γ_n} and w_n = n. By Proposition W,
    (z, (G_n, w_n)) satisfies PCF's (W).
  - PCF's (S) for this system implies (UC), because some label class is full. Theorem U plays the role of PCF's
    Lemma C for this system.
  - PCF Lemma G(i) says the w_t must be unbounded. This matches absorption (ii)–(iii): the (UC) configurations must
    be available at infinitely many n.
  - PCF Lemma B (depth-0 certificates are balanced) is the counting half of Remark W.2.
  - PCF's warning that windows must not come from level data is *not* violated in a way its lemmas exclude.
    - The (W) of G_n comes from level data: the upper part of block P_{n+1} depends on h_v(n) alone.
    - Lemma Q excludes dense colour graphs (uncountable cliques). Lemma Γ(a) is its exact analogue here (agreement
      ≤ ℵ_n on a block of size ℵ_{n+1}), and (UC) asks only for **stars** in Γ_n.
    - Lemma Q′ needs |P| > |Z| + ν, and here |P_{n+1}| = |ω_{n+1}| = |Z|.
  - So the sharpened target is: **a window system in L[K][G_P] whose (S) is a Γ_n-star condition at the capture
    tops** (this is (UC)), or OPP2's (AD^G) rows.
- **Against every first reply υ.** Corollary M.1 needs 𝔖^υ for all υ. So (UC) has to hold for the υ-unseparated
  neighbours, where υ may be a static code (OPP §2.3: binary closures). I have not addressed this. It is a further
  requirement on top of (UC).

**What (UC) asks of a capture [PROVED for the arms, by OPP2 Theorem O5 steps 1–6 (refereed); HEURISTIC
conclusion].**
- Run LABEL Theorem 4.4 below any condition, and let r′ decide ċ(α) = κ, with n(κ) least such that κ < ω_{n(κ)}.
  - κ ∈ U*_m for **every** m ≥ n(κ), because α lies in every stable class.
  - For each m ≥ max(1, n(κ)), the task (m, κ) recurs at ℵ_{m+1} stages of B_m. This is already built into LABEL's
    bookkeeping (the referee's remark): each pair (ξ, β_ξ) is its own stage.
  - Each such stage yields an arm x_ν ∈ (w_ν, w_{ν+1}), so the arms are pairwise distinct, and r′ forces that every
    arm has colour κ.
  - Each arm is H-adjacent to α, with lev(x_ν, α) = m + 1 exactly. By LIT-ρ (b),
    ρ(x_ν, α) ≤ max(ρ(x_ν, w_{ν+1}), ρ(w_{ν+1}, α)) = ρ(w_{ν+1}, α) < ω_{m+1} (LABEL Lemma 4.3(b)), and
    ρ(x_ν, α) ≥ ω_m (Lemma 4.3(d)).
- The capture controls only the arms' heights at the coordinates i ≥ m + 1. The top's coordinate-m height χ(m) and
  its ladder are fixed by SCP_ω (LABEL Lemma 3.1) and by the stages before ω_m (LABEL's "Heights" paragraph and
  Lemma 4.3(c)). This is what OPP2 O4(d) reflects (PROVED, superseding OPP Observation 3.2).

  So (UC) would follow from the missing coordinate-m control, for some block m ≥ max(1, n(κ)): ℵ_{m+1} of the
  block-m arms having m-heights Γ_m-adjacent to χ(m) = h_α(m). (The converse is not shown.)
- **Lemma Γ (Γ_n is thin) [PROVED].**
  - (a) Γ_n has no uncountable clique.
  - (b) For all θ above some bound, the set ω_{n+1} \ Γ_n(θ) of heights that are *not* separated from θ is
    unbounded.
  - (c) The set of θ whose Γ_n-neighbourhood contains a club is nonstationary in ω_{n+1}.

  *Proof.*
  - (a) Let {θ_γ : γ < ω_1} be a Γ_n-clique. Put θ* = sup_γ θ_γ + 1 < ω_{n+1} and Z = (θ*, ω_{n+1}). For each
    ζ ∈ Z the map γ ↦ c^{(n)}_ζ(θ_γ) ∈ ω is not injective on ω_1, so pick a pair p(ζ) ∈ [ω_1]² on which it collides.
    There are ℵ1 < ℵ_{n+1} = |Z| pairs and ω_{n+1} is regular, so some pair {γ, γ′} equals p(ζ) for ℵ_{n+1} many ζ.
    Then c^{(n)}_ζ(θ_γ) = c^{(n)}_ζ(θ_{γ′}) for ℵ_{n+1} many ζ > max(θ_γ, θ_{γ′}), so {θ_γ, θ_{γ′}} ∉ Γ_n. This is a
    contradiction. (This is the counting of KC K.9.)
  - (b) If the set Θ′ of θ whose Γ_n-neighbourhood contains a final segment (β_θ, ω_{n+1}) were unbounded, choose
    θ_γ ∈ Θ′ above sup_{γ′<γ} max(θ_{γ′}, β_{θ_{γ′}}) for γ < ω_1 (regularity of ω_{n+1}). This gives an uncountable
    Γ_n-clique, contradicting (a). So Θ′ is bounded, and for every θ above that bound the complement of Γ_n(θ) is
    unbounded.
  - (c) Suppose Θ = {θ : Γ_n(θ) ∪ {θ} ⊇ C_θ for a club C_θ} is stationary. Choose θ_γ ∈ Θ ∩ ⋂_{γ′<γ} C_{θ_{γ′}} above
    sup_{γ′<γ} θ_{γ′} (γ < ω_1). This is possible since a countable intersection of clubs is club and Θ is
    stationary. Then θ_γ ∈ Γ_n(θ_{γ′}) for γ′ < γ, so this is an uncountable Γ_n-clique, contradicting (a). ∎
- **Meaning [HEURISTIC].** By (c), for every candidate top θ = χ(n) outside a nonstationary set, the set
  ω_{n+1} \ (Γ_n(θ) ∪ {θ}) of heights not separated from θ is stationary. The arms' n-heights must avoid it, and it
  depends on θ. LABEL-type stability at coordinate n can impose lower bounds
  (final segments), and at best club constraints. Those are exactly what Lemma Γ (b), (c) shows to be insufficient.
  So (UC) needs a capture that reads the top's own coordinate-n neighbourhood. This is FABLE9's I3 in its sharpest
  form, and no ℵ_{n+1}-sized model has it (OPP2's balance law, Theorem O4).
- **The missing principle, stated [OPEN].** Define the stable sets U_n with one more parameter: a set Y ⊆ ω_{n+1}
  of allowed n-heights, with the colour k realised by some v in the cone with h_v(n) ∈ Y. LABEL's stabilisation runs
  along ≤_n-descending sequences of length < ω_{n+1}. With Y among the sets Γ_n(θ), it would need a
  ⊆-descending sequence of co-stationary sets (Lemma Γ(c)) to keep a large intersection. The relevant θ is the top
  χ(n), which SCP_ω fixes only after the stabilisation. This is the circularity: the stable sets are computed
  before the top's coordinate-n neighbourhood is known.
  - *A prescribed class of tops does not help* (referee; this withdraws an earlier HOPE). Suppose the tops are drawn
    from Θ_n and all Γ_n(θ), θ ∈ Θ_n, contain a common set S. Then S ∩ Θ_n = ∅, since Γ_n is irreflexive. By
    absorption (i), Opponent adds 1_{Θ_n}(h_v(n)) to every label, for free. Then the same-label arms of a top in Θ_n
    have m-heights in Θ_n, never in S. So adjacency would be needed inside Θ_n, which is the static-class repair
    below.
- **Why the two obvious repairs fail [SKETCH (both kills refereed as SKETCH); the kernel is Lemma Γ(a) and
  irreflexivity].** LABEL's capture is
  *self-witnessing*. The top α shows that its colour κ is stable by satisfying the property that defines the stable
  class, and then the same property, inside smaller cones, yields the arms.
  - *Parametrised stability.* Stabilise U_n(q, y, g; θ) for all θ < ω_{n+1} at once. The parameter space has
    ℵ_{n+1} points, so this plausibly needs ≤_n-descending sequences of length ω_{n+1}. That is not checked, but it
    is not the problem. The problem is the defining property P(v; θ): α must satisfy P(α; χ(n)) with
    h_α(n) = χ(n), so P cannot be "h_v(n) ∈ Γ_n(θ)" (Γ_n is irreflexive). If P is "h_v(n) ∈ Γ_n(θ) ∪ {θ}", the
    arms returned may have h_x(n) = χ(n), and then they agree with α on all of block P_{n+1} above χ(n).
  - *A static class.* P(v) = "h_v(n) ∈ Y" with Y fixed in advance. Self-witnessing puts the possible tops in Y. For
    the arms of every possible top to be Γ_n-adjacent to it, the possible tops would have to form a Γ_n-clique
    inside Y. SCP_ω's tops are unboundedly many (min C_{χ(n)} > g(n) for every g), so this clique would be
    uncountable, contradicting Lemma Γ(a).
  - *What self-witnessing can still do (the referee's U² trick) [SKETCH].* Also stabilise U²_n, the colours realised
    in every cone at two different n-heights, and put the joint staircase into SCP_ω's parameter x. Let
    n ≥ max(1, n(κ)), so κ < ω_n ⊆ M′^{(n)}. If κ ∈ U*_n ∖ U²*_n, then κ has a unique height θ_κ, definable from the
    parameters. So θ_κ ∈ M′^{(n)} (SCP_ω (a)), and θ_κ < χ(n) = h_α(n), because M′^{(n)} ∩ ω_{n+1} has no maximum. But α realises κ at χ(n), a contradiction. So arms
    with h_x(n) ≠ χ(n) can be captured. (The modified task set lies in M′^{(n+1)}, since χ(n) < ω_{n+1} ⊆ M′_ν for
    ν ∈ B_n. It is cofinal by U². Third referee.)
    - The same trick with "meets Γ_n(θ) for every θ" gives only χ(n) ≈_n θ_κ, which is no contradiction (Lemma Γ(c)).
    - So coordinate n can be controlled up to inequality, but not up to Γ_n-adjacency.
  - [HEURISTIC] So (UC) seems to need a capture that is not self-witnessing at coordinate n: the top's n-height and
    the arms' n-heights produced by different mechanisms. This is FABLE9's I3 and OPP2's balance law (O4), with a
    reason why LABEL-type stability does not supply it.
- **A second mechanism: generic colourings with promises [HOPE; obstacles (a), (b) PROVED, (c)–(e) unchecked
  requirements].** The colourings c^{(n)}_ζ
  are Row's choice. If they are added generically, the fusion can separate each arm from the top *after* the arm's
  colour is decided. It does this by adding a promise "c_ζ(h_{x_ν}(n)) ≠ c_ζ(χ(n)) for all ζ ≥ β_ν", where β_ν is
  the part already decided. That is a mechanism other than heights, so the self-witnessing circle is avoided, once
  the arms have h_x(n) ≠ χ(n) (obstacle (d)). The obstacles:
  - (a) *Nothing new from P.* P adds no ℵ_ω-sequences, so every c^{(n)} in L[K][G_P] lies in L[K]. A new forcing Q
    adding subsets of ω_{n+1} is needed, and it must preserve SCP_ω and χ(H) > η.
  - (b) *Full conditions make Q trivial.* If conditions ⟨c_ζ : ζ < β⟩ with β = ω_{n+1} are allowed, they are dense,
    so the generic colouring lies in the ground model, and a density argument must handle a fixed colouring: the
    original problem. So conditions must have β < ω_{n+1}.
    But block n of the fusion has ℵ_{n+1} stages. Each decision r ⊩ ċ(x_ν) = k may raise β, so the fusion may
    have no lower bound at stage ω_{n+1}. Some decision-with-bounded-β property of P × Q is needed.
    [HEURISTIC] This looks fundamental. A Q-part that survives linear fusions of length ω_{n+1} + 1 through
    arbitrary decisions of ℵ_ω-valued names is close to ω_{n+1}-distributive for such names. An ω_{n+1}-distributive
    Q adds no new ω_{n+1}-sequences of ordinals below ℵ_ω, and so no new colourings c^{(n)}. So the promise mechanism
    needs a fusion that is not linear in Q (side conditions, or a master-condition argument), or promises made
    outside block n. Forcing Q first does not help: over V[G_Q] the colourings are fixed. This matches GUESS §2
    (Theorem 2.2): a generic that is too closed cannot create a Row win.
  - (c) *Colourability of promises.* Each c_ζ must be proper on G^{(n)}↾ζ ∪ (promises)↾ζ. One fusion adds one star
    per coordinate (centre χ(n), above everything in the models that built it). Across a descending sequence of
    fusions, the stars must keep G^{(n)} ∪ Pr countably chromatic on initial segments. The new centres are fresh,
    but old leaves can recur, so this needs a bookkeeping argument that is not yet given.
  - (d) *Equal heights.* No promise can separate h_x(n) = χ(n). The U² trick above supplies arms with
    h_x(n) ≠ χ(n) (SKETCH).
  - (e) *Labels that read the generic* (referee). A label can read the colouring generic at finitely many
    coordinates, at cost ≤ 2^{ℵ_{m+1}} = ℵ_{m+2} per coordinate. A promise at block m contradicts the later decision
    ċ(α) = κ whenever κ reads coordinate m. So promises must be made selectively. One must show that every κ has
    some block m ≥ n(κ) where the promise stays compatible with the decision of ċ(α).
  - If (a)–(e) can be met, this gives (UC) and hence Row's win of 𝔖^{0,T} (Theorem U). It is the most concrete Row
    route found in this session, and (b) looks like the hard part.
- **Opponent's absorption [PROVED].** (UC) quantifies over all labellings, so Opponent may refine any label by data
  of few values.
  - (i) *Static countable partitions are free.* Let π_n: ω_{n+1} → ω (n ≥ 1) be arbitrary. If (UC) holds, it holds
    with arms satisfying π_n(h_x(n)) = π_n(h_α(n)) for every n. Apply (UC) to c′(v) = (c(v), ⟨π_n(h_v(n))⟩_n): this
    has |ran c| · ℵ0^{ℵ0} = |ran c| · ℵ1 ≤ η labels (GCH).
  - Consequence: if Row refines his colourings to c′_ζ(θ) = ⟨c^{(n)}_ζ(θ), π_n(θ)⟩, Γ_n grows to Γ_n ∪ K_{π_n},
    the complete multipartite graph of π_n. But (UC) for the new rows is equivalent to (UC) for the old. The
    direction (⇒) applies (i): arms with equal π_n-colours are not joined by K_{π_n}. The direction (⇐) holds
    because Γ_n grows, and (UC) depends on the rows only through Γ_n. So the "large" part of Γ_n is
    useless to Row.
  - (ii) *Finitely many coordinates.* If γ_n is a proper colouring of Γ_n, Opponent may add γ_n(h_v(n)) for finitely
    many n, chosen as part of the label. (UC) at α then needs an n outside the chosen set. This costs χ(Γ_n)
    labels. For n ≥ 2, χ(Γ_n) ≥ χ(G^{(n)}) ≥ ℵ_n: v ↦ h_v(n) maps NOTK's H^{(n−1)} homomorphically into G^{(n)},
    and χ(H^{(n−1)}) > ℵ_{n−1} (NOTK Theorem R_{n−1}(b); referee). [PROVED]
    Each label κ is captured in *every* block m ≥ max(1, n(κ)) (see above). Absorbing a finite set F of coordinates
    removes only the blocks m ∈ F. (An earlier version said that absorption pushes the capture one block up; the
    referee showed this is wrong. However a label is coded, it is captured in every block ≥ max(1, n(κ′)).)
    [HEURISTIC] The remaining blocks m ∉ F pose the same question, so absorption does not refute (UC).
  - (iii) *Not all coordinates.* Opponent cannot absorb Γ_n at all coordinates at once.
    - The cost is already too high by (ii): χ(Γ_n) ≥ ℵ_n.
    - Independently: the map v ↦ ⟨γ_n(h_v(n)) : n ≥ N⟩, with γ_n a proper colouring of G^{(n)} ⊆ Γ_n, is a proper
      colouring of H. An H-edge of level ℓ is G^{(i)}-adjacent at every i ≥ ℓ, in particular at i = max(ℓ, N). So
      ∏_{n≥N} χ(G^{(n)}) ≥ χ(H) > η for every N (LABEL 4.4), and by GCH the χ(G^{(n)}) are unbounded in ℵ_ω. This
      is SINGULAR's reduced-product remark made quantitative, and it is weaker than NOTK's bound.
    - [HEURISTIC] This is why (UC) is not refuted by absorption.
- **Verdict on the refocused question.**
  - For Row's side of 𝔖^0 in L[K][G_P] with Theorem-B rows, (UC) is *sufficient* (Theorem U, PROVED). It is
    necessary only modulo neighbours of level ≥ n + 2, empty windows (removable by Opponent), and the rules υ ≠ 0.
    (UC) is a pure capture statement at coordinate n for level-(n+1) edges. Since Row wins 𝔖^{0,T} ⇒ Row wins 𝔖^0
    (more pairs are counted), Theorem U also gives the untargeted game.
  - No known capture gives (UC): Lemma Γ, the self-witnessing obstruction and OPP2's balance law (Theorem O4).
  - So the Row side is **OPEN**. [HEURISTIC] The evidence says that rows not built from Theorem B are needed: rows
    whose block P_{n+1} is separated by something the block-n models can control. OPP2's (AD^G_i) rows
    (Proposition O6, with O5) are such rows, and their existence is OPP2's open question (Q-AD). The Theorem-B
    alternative is (UC), or the homomorphism form above. The parallel mechanism found here is generic colourings
    with promises (HOPE).
  - K.9 and Lemma Γ(a) constrain any such rows: on a block of size ℵ_{n+1}, no uncountable family of row-types is
    pairwise separated. So separation must be *relational* (edge-dependent), as in Theorem B, and carried by a graph
    on the block's index set with no uncountable cliques, whose adjacency the capture can steer at the block's own
    coordinate.

## 3C. Fourth session: (W) for the free-coordinate rows, and Row's side of (RL^π) (1 Jan 2027, after 14:47)

*Sources.*
- [G] = GUESS.md: Lemma 8.1, §§8.6–8.9, 8.14, 8.15.
- [O3] = ../../p1175h/notes/OPP3.md: §§P1–P3 and §F.
- [U] = ../../p1175h/notes/U.md: §1 and Proposition 9.1.
- [F] = ../../p1175f/README.md: §2 (walks), Def 5.0, Lemma 4.1 and Theorem 4.2.
- [AUD] = p1175audit/AUDIT.md: item 6 and item 8, O1.
- [F11] = p1175ideas/IDEAS-FABLE11.md: I1, I2, I4.
- [Sh922] = S. Shelah, *Diamonds*, Proc. AMS 138 (2010). Cited, not re-proved: if 2^μ = μ⁺, then ◇_{μ⁺}(S) holds
  for every stationary S ⊆ {δ < μ⁺ : cf δ ≠ cf μ}.

*Constraint adopted* (coordinator, [AUD] item 6): **fixed rows.**
- Row plays the π-rows of [G] 8.9 with [O3] F4's anti-tags, and targets T^H_a, the H-neighbours.
- What reacts is only the fusion: which vertex becomes an arm, and which R-values the top gets. No Row move depends
  on υ or on σ.
- The target is (RL^π) ([O3] F1, [AUD] O1): in V* = L[K][G_P × G_R], or W_η[P^η × R^η], every assignment
  a ↦ (k_a, u_a) has a targeted match.
- With Lemma 3C.1 this is a Row winning strategy in 𝔊^{T,W} with fixed rows. [AUD] (a) shows this form transfers
  to W_η⁺.

### 3C.0 Results

- **3C.1** (W) for the π-rows, plain and anti-tagged: **PROVED**, in both the covering form and the count form.
  This settles [AUD] item 8's label conflict.
- **3C.2** The ladder-extension relation ⊴: **PROVED**. Let ν be a limit stage. An arm x with w_ν ⊴ x reads every
  vertex below w_ν through exactly the top's ρ-data.
  - So such an arm has no accidental old-layer points.
  - Every reply rule that reads only ρ-data gives the arm and the top equal replies there.
- **3C.3** Interval killing (IK): **PROVED**. The top's anti-tags kill the arm's own interval [w_ν, x_ν], which has
  a single owner.
  - Every arm's window then lies in a set W′(ν) of size ≤ ℵ_m. W′(ν) is fixed at stage ν and does not depend on the
    arm. This removes [O3] F5's "catch".
  - For ⊴-arms the window itself can be computed at stage ν.
  - For ⊴-arms, block m + 1 adds to the window only the point χ(m) and the interval (h_x(m), min(β, θ*)], beyond what
    block m gives. This is [F11] I4's first test.
- **3C.4** The ◇-reduction: **PROVED** modulo [G] §8.8 and [O3] F4's (Stat) and (Sp). These were SKETCH; they are PROVED
  in §3E (3E.1, 3E.2, Corollary 3E.2′).
  - ◇ in the ground, which follows from GCH by [Sh922], guesses the top's reply on W′(ν). It does so for every value
    that any extension can force, so the P × R-names cause no trouble.
  - (RL^π) then follows from one liveness statement, (LIVE).
- **3C.5** Liveness.
  - The top witnesses its own pattern, but at its own free value θ*, not at a neighbour (PROVED).
  - The π-coding of [G] 8.14 (b), made uniform in the first coordinate, refutes LIVE in full-domain form. This holds
    at every level, for every top-dependent domain that contains a block row, and also when θ* is chosen late as in
    [F11] I1 (PROVED). So the scope of 8.14 (b) extends from fixed T to top-dependent T, for full-domain matching
    only (matching on all of W′(ν)). Window matching is not covered.
  - Two things remain OPEN: window-LIVE, and the ⊴-capture [the ⊴-capture is REFUTED against the label ℓ, §3D.2]. The naive global form of the ⊴-capture is impossible
    (PROVED).
  - [F11] I2's refined stability sets are not monotone in the triple order (PROVED).
- **3C.6** On "choose the top's ρ-data after the arms": shared fixed coordinates cannot be killed (PROVED).
- **3C.7** [F11] I1 + I2, and the overlap with [G] 8.14 (b).
  - Theorem 3C.4 runs with late θ* ([G] 8.17B) (PROVED).
  - Late θ* does not escape 8.14 (b) in full-domain form (PROVED). What is left is window-LIVE.
  - A Fodor count (PROVED): a defence whose bound climbs with the stage cannot be rescued by choosing β in a club.
    So I1 needs I2.
  - I2 in a monotone form, y ⪯ v: PROVED monotone. Its stabilisation along limits is OPEN, and that is the core
    of the ⪯-capture [the ⪯-capture is REFUTED: OPP5 Proposition S, and §3D.2 (e)].
  - Upper-part tags keep (W) (PROVED).
- **3C.8** OPP4's crux E5.
  - A uniform parity rule removes E5's counting conflict, leaving a liveness question (PROVED).
  - Pinning (PROVED): by folding one natural number, every Opponent forces {0} × A into every same-label window. So
    (RL^π) implies that Row wins the A-game on the rows Φ. For π-readers this is [G] 8.14 (b), the guess agent's line.
  - ⊴-stabilisation inside the fusion: SKETCH [REFUTED as a route to window-LIVE, §3D.2′ (b)].

### 3C.1 (W) for the π-rows

*Rows.*
- Φ^π is as in [G] 8.9.
- Φ^{π,τ} is Φ^π with [O3] F4's anti-tags. These are R-data τ_v(j, ζ), τ′_v(c) ∈ ω.
  - The copy clause becomes R_j(v)(ζ) = 2·⟨R_{j−1}(v)(e^{j−1}_v(ξ^v_ζ)), τ_v(j, ζ)⟩ + 1 for ζ ≤ ht_{j−1}(v), j ≥ 2.
  - The first components become ⟨Φ(a)(ψ_a c), τ′_a(c)⟩.
- An R-condition gives every vertex of its domain all of its data: π_m(v) for m ≥ 1, τ_v and τ′_v.

**Lemma 3C.1 [PROVED, modulo LIT-ρ, the proof of [F] Theorem 4.2, [G] Lemma 8.1 and p1175e Lemma 8.2].** Let z be
the realisation rows of Φ^π, or of Φ^{π,τ} for any values of τ, τ′, with targets T^H.
- **(a) Covering.** For every b there is 𝒲_b ⊆ [D_b]^{<η} with |𝒲_b| ≤ η such that every H-edge b < a has
  J_ba ⊆ W for some W ∈ 𝒲_b. 𝒲_b is defined from ρ, ρ̄, the pred_{j−1}(b), the e^{j−1}_b and ψ_b only, with no
  row values and no R-data. So Row's moves are never faulty.
- **(b) Count.** For every b and i ≥ 1, the set {J_ba : b < a, {b, a} ∈ H, lev(b, a) = i} has at most ℵ_{i+1}
  members, each of size ≤ ℵ_i. So there are at most η windows in all.

*Proof.* Fix an H-edge b < a. Let i = lev(b, a), r = ρ(b, a) and r̄ = ρ̄(b, a); both are < ω_i ([F] 4.1 (iii)).
Write A = agree(Φb, Φa) for either version, A_j = A ∩ P_j, and s_b = ht_{j−1}(b), s_a = ht_{j−1}(a).
- *Blocks j ≥ i + 1.* Here b <_{j−1} a, and {b, a} ∈ H_{j−1}, since an H-edge lies in H_{j′} for every j′ ≥ lev.
  Go through the three ranges of [F] 4.2 with u = b and v = a.
  - ζ > s_a. Both values come from the upper part, which τ does not change: 2·⟨d^j_ζ(b), E^{j−1}_b(ζ)⟩ and
    2·⟨d^j_ζ(a), E^{j−1}_a(ζ)⟩ ([G] 8.1 with I = ω ∖ {0}). Equal values would give d^j_ζ(b) = d^j_ζ(a), which [F] 4.2
    excludes. So there is no agreement. This is the only check not already in [U] 9.1.
  - s_b < ζ ≤ s_a: an even value against an odd one. No agreement.
  - ζ = s_b: one point.
  - ζ < s_b, with ξ = ξ^b_ζ = ξ^a_ζ. Either ξ ∈ Inc(b, r̄) := {ξ < b : ρ̄(ξ, b) ≤ r̄}, or ρ̄(ξ, b) > r̄, and then
    e_b(ξ) = e_a(ξ) by (2.5). In the second case:
    - for Φ^π, ζ ∈ A_j iff e_b(ξ) ∈ A_{j−1};
    - for Φ^{π,τ}, ζ ∈ A_j iff e_b(ξ) ∈ A_{j−1} and τ_b(j, ζ) = τ_a(j, ζ), since the pairing is injective.
- *First coordinates.* J_ba = J¹ × A, where J¹ is the set of c < b at which the first components agree.
  - Let Δ = {c < b : ψ_a(c) ≠ ψ_b(c)}. Then Δ ⊆ Δ′(b, r) := {c < b : ρ(c, b) ≤ r}. Indeed, if ρ(c, b) > r, then
    LIT-ρ (b), (c) give ρ(c, a) = ρ(c, b). For c′ < c, the conditions ρ(c′, a) = ρ(c, a) and ρ(c′, b) = ρ(c, b)
    are then equivalent, so both components of ψ agree (p1175e 8.2).
  - For c ∉ Δ, c ∈ J¹ implies ψ_b(c) ∈ A. For Φ^{π,τ} it also needs τ′_b(c) = τ′_a(c).
  - |Δ′(b, r)| ≤ |r| + ℵ0 ≤ ℵ_{i−1} (ℵ0 if i = 1).
- *(a)* Let W_j(b, r̄) = P_j for j ≤ i. For j > i let
  W_j(b, r̄) = {s_b} ∪ {ζ < s_b : ξ^b_ζ ∈ Inc(b, r̄)} ∪ {ζ < s_b : e_b(ξ^b_ζ) ∈ W_{j−1}(b, r̄)}.
  - By induction on j, A_j ⊆ W_j(b, r̄).
  - |W_j(b, r̄)| ≤ ℵ_i: |P_{≤i}| = ℵ_i, |Inc(b, r̄)| ≤ |r̄| + ℵ0 by (2.4), and e_b and ζ ↦ ξ^b_ζ are injective.
  - Let W(b, r̄) = ⋃_j W_j(b, r̄). Then J_ba ⊆ W*(b, r, r̄) := (Δ′(b, r) ∪ ψ_b⁻¹[W(b, r̄)]) × W(b, r̄), a set of
    size ≤ ℵ_i < η.
  - Put 𝒲_b = {W*(b, r, r̄) : r, r̄ < η}. It uses no row value and no R-datum, so the same 𝒲_b serves Φ^π and every
    Φ^{π,τ}.
- *(b)* Fix b and i.
  - A_{≤i} ⊆ P_{≤i}: at most 2^{ℵ_i} = ℵ_{i+1} choices.
  - For j > i, given r̄ and A_{j−1}, A_j is the union of two sets:
    - a subset of {ζ < s_b : ξ^b_ζ ∈ Inc(b, r̄)} ∪ {s_b}, which has at most ℵ_{i−1} + 1 points;
    - a subset of the coherent set {ζ < s_b : ρ̄(ξ^b_ζ, b) > r̄, e_b(ξ^b_ζ) ∈ A_{j−1}}, which has ≤ |A_{j−1}| ≤ ℵ_i
      points. For Φ^π it is the whole coherent set; for Φ^{π,τ} it is an arbitrary subset.

    So there are ≤ 2^{ℵ_i} = ℵ_{i+1} choices per block, and ℵ_{i+1}^{ℵ0} = ℵ_{i+1} for the whole sequence
    (cf ℵ_{i+1} > ω). With r̄ < ω_i, A has ≤ ℵ_{i+1} possibilities.
  - Given A and r, J¹ ∩ Δ′ is a subset of Δ′ (≤ ℵ_i choices). J¹ ∖ Δ′ is a subset of ψ_b⁻¹[A] ∖ Δ′: all of it for
    Φ^π, any subset for Φ^{π,τ} (≤ 2^{ℵ_i} choices).
  - So there are ≤ ℵ_{i+1} windows per level, and Σ_i ℵ_{i+1} = η in all. ∎

*Remarks.*
- For Φ^π, (b) is Lemma 2.2's count, and (a) is [G] 8.9 (a), each with the upper-part check of the first bullet
  added. So [O3] F1's "(W) SKETCH" and Remark P4 can be read as PROVED for these rows ([AUD] item 8).
- The E-data enter only in two places. In blocks j ≤ i they lie inside A_{≤i}, which is counted as arbitrary. In the
  upper parts of blocks j > i, d separates. This is [O3] F1's sketch, now checked.
- (a) also covers the top of 3C.3, since 𝒲_b never reads τ.
- 𝒲_b is defined from P-data only. So (a) holds in every model in which the rows are played, in particular in
  W_η[P^η × R^η]. [G] 8.15 (c) notes that the row lemmas use only □ and (A).

### 3C.2 Ladder extension

We use the walk formula of [F] §2. For c < v,

  ρ(c, v) = max({tp(C_v ∩ c), ρ(c, min(C_v ∖ c))} ∪ {ρ(ξ, c) : ξ ∈ C_v ∩ [η_{cv}, c)}),

where η_{cv} is the largest accumulation point of C_v ∩ (c + 1) (0 if there is none), and

  ρ̄(c, v) = 2^{ρ(c,v)} · (2 · tp{ξ ≤ c : ρ(ξ, v) ≤ ρ(c, v)} + 1).

C-sequences have C_{γ+1} = {γ}, and C_δ is club in δ for limit δ.

**Definition.** For y < v < λ, y ⊴ v iff y ∈ C_v and C_v ∩ y = C_y. That is, v's ladder end-extends C_y ∪ {y}.

**Lemma 3C.2 [PROVED from the walk formula and [F] Def 5.0].**
- (a) ⊴ is transitive.
- (b) If y ⊴ v, then ρ(c, v) = ρ(c, y) and ρ̄(c, v) = ρ̄(c, y) for every c < y. Hence, for every i ≥ 1:
  - pred_i(v) ∩ y = pred_i(y);
  - ξ^v_ζ = ξ^y_ζ for ζ < ht_i(y);
  - e^i_v↾pred_i(y) = e^i_y↾pred_i(y);
  - ψ_v↾y = ψ_y↾y.
- (c) In the fusion of [G] §8.8: w_μ ⊴ w_ν for limit μ < ν with ν limit, and w_ν ⊴ α for every limit ν < ℵ_ω.
- (d) If y is a limit ordinal and y ⊴ v, then ρ(y, v) = otp(C_y). In particular, w_ν ⊴ x gives ρ(w_ν, x) = ν.
- (e) ⊴-cones are nonempty above every condition. Let p ∈ P and y ≤ γ_p with otp(C_y) < ℵ_ω. Add the ladders
  C_{γ_p+k+1} = {γ_p + k} (k < ω) and C_z = C_y ∪ {y} ∪ {γ_p + k : k < ω}, where z = γ_p + ω. The result is a
  condition, and y ⊴ z.
- (f) If ⟨y_ξ : ξ ≤ δ⟩ is pairwise ⊴-increasing (y_ξ ⊴ y_ξ′ for all ξ < ξ′ ≤ δ), then {y_ξ : ξ < δ} ⊆ C_{y_δ}, so
  otp(C_{y_δ}) ≥ δ. Successive ⊴ steps alone do not give this at limits (referee).

*Proof.*
- (a) Let y ⊴ y′ ⊴ v. Then y ∈ C_{y′} = C_v ∩ y′ ⊆ C_v, and C_v ∩ y = C_{y′} ∩ y = C_y.
- (b) Let c < y.
  - C_y is cofinal in y: if y = γ + 1, then C_y = {γ} and c ≤ γ; if y is a limit, C_y is club. So min(C_y ∖ c)
    exists, and, since C_v ∩ y = C_y, min(C_v ∖ c) = min(C_y ∖ c).
  - C_v ∩ (c + 1) = C_y ∩ (c + 1). So tp(C_v ∩ c) = tp(C_y ∩ c), η_{cv} = η_{cy}, and
    C_v ∩ [η_{cv}, c) = C_y ∩ [η_{cy}, c).
  - So every term in the walk formula for ρ(c, v) equals the matching term for ρ(c, y); the recursive terms have
    the same arguments. Hence ρ(c, v) = ρ(c, y).
  - ρ̄(c, ·) reads ρ only at points ξ ≤ c < y, so ρ̄(c, v) = ρ̄(c, y).
  - pred_i(v) ∩ y = {ξ < y : ρ(ξ, v) < ω_i} = pred_i(y). This is an initial segment of the chain pred_i(v)
    ([F] 4.1 (i)), so the ζ-th elements agree for ζ < ht_i(y). e^i and ψ are computed from ρ̄ and ρ below y.
- (c) At limit stages C_{w_ν} = {w_μ : μ < ν} ([G] 8.8, the limit rule), and C_α = {w_μ : μ < ℵ_ω}. So w_ν ∈ C_α and
  C_α ∩ w_ν = C_{w_ν}. Likewise, for limit μ < ν, w_μ ∈ C_{w_ν} and C_{w_ν} ∩ w_μ = C_{w_μ}.
- (d) tp(C_v ∩ y) = otp(C_y). The term min(C_v ∖ y) = y contributes ρ(y, y) = 0. y is an accumulation point of C_v,
  since C_y is cofinal in y and has no last element. So η_{yv} = y, and the last set in the formula is empty.
- (e) The accumulation points of C_z below z are those of C_y, together with y itself if y is a limit. At such a
  point δ, C_z ∩ δ = C_δ, and C_z ∩ y = C_y. The points γ_p + k are isolated. otp(C_z) = otp(C_y) + 1 + ω ≤ ℵ_ω.
  Coherence elsewhere is inherited from p.
- (f) By (a), y_ξ ⊴ y_δ, so y_ξ ∈ C_{y_δ}. ∎

**Corollary 3C.2′ (no accidental old-layer points for ⊴-arms) [PROVED from 3C.2 (b), (c)].** Let ν be a limit stage
and w_ν ⊴ x. Then ψ_x↾w_ν = ψ_α↾w_ν, and for every i, pred_i(x) ∩ w_ν = pred_i(α) ∩ w_ν with e^i_x = e^i_α there.
Consequently:
- *All agreements below w_ν are coherent.* This holds for first coordinates c < w_ν, and for block coordinates ζ
  whose vertex ξ^α_ζ is < w_ν. (A point of w_ν × η can have a second coordinate over a vertex ≥ w_ν. There (IK)
  applies, not coherence; this was corrected after the referee.) A first coordinate c < w_ν is read at the same coordinate, ψ_x(c) = ψ_α(c). A block coordinate ζ with
  ξ^α_ζ < w_ν is copied from the same coordinate, e_x(ξ) = e_α(ξ). So the Inc/accidental split of [F] 4.2 and
  [O3] F5 does not arise there.
- *Reply rules that read only ρ-data agree.* Let u_v(c, ξ) = h(c, ξ, ρ(c, v), ρ̄(c, v), ψ_v(c)) for a fixed h. Then
  u_x = u_α on w_ν × η. So [O3] F5's attack on accidental points, "replies that read countable-valued functions of
  (ρ(c, a), otp)", has nothing to act on.

*Proof.* Apply 3C.2 (b) to w_ν ⊴ x and to w_ν ⊴ α (3C.2 (c)). ∎

### 3C.3 Interval killing and domains fixed at stage ν

Fix a fusion as in [G] §8.8 for Φ^{π,τ}, with top α. Its arms are the vertices x = x_ν captured at stages ν ∈ B_m.
For each of them, lev(x, α) = m + 1, π_m(x) ∈ N(θ*_m), w_ν < x < w_{ν+1} and ρ(x, w_{ν+1}) = 0. Put
K_1 = max(h_α(m), θ*_m) + 1 and let E(ν), Ē(ν), N_x, N̄_x be as in [O3] F2.

**Top rule (IK).** For every arm x_ν:
- τ′_α(c) ≠ τ′_{x_ν}(c) for every c ∈ [w_ν, x_ν);
- τ_α(j, ζ) ≠ τ_{x_ν}(j, ζ) for every j with x_ν <_{j−1} α and every ζ ≤ ht_{j−1}(x_ν) with ξ^α_ζ ∈ [w_ν, x_ν].

**Lemma 3C.3 [PROVED modulo [G] §8.8 and [O3] F2, F4].**
- **(a) Legal.** (IK) can be met together with F4's kill rule at the stages in C_m:
  - Each first coordinate c lies in at most one interval [w_ν, w_{ν+1}).
  - Each pair (j, ζ) determines one vertex ξ^α_ζ, and that vertex lies in at most one such interval.
  - With F4's spacing (Sp), each coordinate carries at most one further constraint. So every value of τ_α and τ′_α
    has to avoid at most two values.
  - The top α lies in no earlier R-domain. The arms' τ-values are decided by p_{ν+1}, since x_ν ∈ dom p_{ν+1} with
    all of its data.
  - No stability set of §8.8 mentions τ, so the capture is unchanged.
- **(b) Windows without ⊴.** Let ν ∈ C_m ∩ B_m be a limit. Then J_{x_ν α} ⊆ W′(ν) := Z′(ν) × Y′(ν), where:
  - Y′^{(j)}(ν) = P_j for j ≤ m, and Y′^{(m+1)}(ν) = K_1;
  - Y′^{(j)}(ν) = ht_{j−1}[(Ē(ν) ∪ (e^{j−1}_α)⁻¹[Y′^{(j−1)}(ν)]) ∩ pred_{j−1}(α) ∩ w_ν] for j ≥ m + 2;
  - Y′(ν) = ⋃_j Y′^{(j)}(ν) and Z′(ν) = E(ν) ∪ (ψ_α⁻¹[Y′(ν)] ∩ w_ν).
- **(c) Properties of W′(ν).**
  - |W′(ν)| ≤ ℵ_m.
  - W′(ν) is increasing and continuous in ν.
  - It does not depend on the arm.
  - It is determined at stage ν. It is computed from K_1, the heights of the vertices < w_ν, and ρ(·, α) and
    ρ̄(·, α) on w_ν. The walk formula reads the last two off p_ν and C_α ∩ (w_ν + 1) = {w_μ : μ ≤ ν}.
- **(d) Windows of ⊴-arms.** Let ν be a limit and w_ν ⊴ x_ν. Then (b) holds without F4's spacing (Sp), with the
  smaller domain Ô(w_ν) := (ψ_{w_ν}⁻¹[Ŷ] ∩ w_ν) × Ŷ, where:
  - Ŷ^{(j)} = P_j for j ≤ m, and Ŷ^{(m+1)} = K_1;
  - Ŷ^{(j)} = ht_{j−1}[pred_{j−1}(w_ν) ∩ (e^{j−1}_{w_ν})⁻¹[Ŷ^{(j−1)}]] for j ≥ m + 2.

  Moreover, the window lies in the *τ-free window* M̂(x), which is computed from the seed a_x :=
  A_{xα} ∩ (P_{≤m} ∪ K_1) alone:
  - Â^{(j)} = ht_{j−1}[pred_{j−1}(w_ν) ∩ e_{w_ν}⁻¹[Â^{(j−1)}]] for j ≥ m + 2, with Â^{(≤m+1)} = a_x;
  - Ĵ¹ = ψ_{w_ν}⁻¹[Â] ∩ w_ν, and M̂(x) = Ĵ¹ × Â.

  The exact window is M̂(x) cut down by the τ- and τ′-agreement sets. It is *not* determined at stage ν when F4's
  kill rule is kept: a later arm x_ν′ ∈ C_m can constrain τ_α at vertices of N̄_{x_ν′} ∩ w_ν (referee, F1).
  M̂(x) does not read τ_α, so it is determined once the seed is. For ⊴-arms F4 is not needed: (IK) alone gives
  (d).

  The seed is computed from Φx↾P_{≤m+1} and Φα↾P_{≤m+1}. The P × R-data that enter Φα↾P_{≤m+1} (heights, pred_i,
  π, τ) are fixed by stage ω_m. The colour values d^j_ζ(α), j ≤ m + 1, are names about the top. The window form of
  3C.4 therefore guesses them: see the *fix* after the definition of M(v) there.
- **(e) Block m + 1 for ⊴-arms.** In (d), write β = π_m(x) and θ* = θ*_m. Then
  A^{(m+1)} ⊆ ht_m[e_{w_ν}⁻¹[A^{(m)}] ∩ pred_m(α)] ∪ {χ(m)} ∪ (h_x(m), min(β, θ*)].
  So, beyond what block m gives, block m + 1 adds one point and the interval (h_x(m), min(β, θ*)]. That interval is
  empty when min(β, θ*) ≤ h_x(m).

*Proof.*
- (a) As stated.
- (b) Take the blocks in turn.
  - Block j ≤ m + 1: A^{(j)} ⊆ P_j for j ≤ m, and A^{(m+1)} ⊆ K_1 ([O3] F2 (c)).
  - Block j ≥ m + 2, where x <_{j−1} α:
    - coordinates ζ > s_x have no agreement (d and parity, [F] 4.2);
    - coordinates ζ ≤ s_x with ξ^α_ζ ∈ [w_ν, x] are killed by (IK);
    - for ξ^α_ζ = ξ < w_ν, [O3] F2 (d) gives two cases: ξ ∈ Inc_x, or ξ is coherent. Inc_x ∩ w_ν ⊆ Ē(ν) ∪ (N̄_x ∩ w_ν)
      by [O3] F2 (b), and F4 kills N̄_x at stages in C_m.

    So A^{(j)} ⊆ ht_{j−1}[(Ē(ν) ∪ e_α⁻¹[A^{(j−1)}]) ∩ pred_{j−1}(α) ∩ w_ν], and A ⊆ Y′(ν) by induction on j.
  - First coordinates:
    - c ∈ [w_ν, x) is killed by (IK);
    - c < w_ν either lies in Δ′_x ∩ w_ν = E(ν) ∪ (N_x ∩ w_ν) ([O3] F2 (a)), where F4 kills N_x; or ψ_x(c) = ψ_α(c),
      and then agreement needs ψ_α(c) ∈ A ([O3] F2 (e)).

    So J¹ ⊆ Z′(ν).
- (c) Each property in turn.
  - *Size.* |E(ν)|, |Ē(ν)| ≤ ℵ_m by LIT-ρ (a) and (2.4). The other sets are images under injections: ht_{j−1} on the
    chain pred_{j−1}(α), e_α and ψ_α. And |P_{≤m}|, |K_1| ≤ ℵ_m.
  - *Increasing and continuous.* E, Ē and w_ν are increasing and continuous in ν. Induct on j.
  - *Determined at stage ν.* Let c < w_ν. The walk from α to c starts at min(C_α ∖ c) ∈ {w_μ : μ ≤ ν}, and it uses
    only tp(C_α ∩ c), η_{cα} and C_α ∩ [η_{cα}, c). All of these are read off {w_μ : μ ≤ ν}, and the rest of the
    walk lies inside p_ν ([F] Remark 5.1′). K_1 is fixed before the fusion: h_α(m) = χ(m) comes from SCP_ω.
- (d) By Corollary 3C.2′, every ξ < w_ν and every c < w_ν is coherent. So there are no Inc points, no E(ν) and no
  N-layers below w_ν, and (IK) handles [w_ν, x]. Agreement at a coherent coordinate ζ holds iff agreement holds at
  e(ξ) in block j − 1 and the τ-values agree. This gives the recursion exactly; J¹ is similar.
  - The seed: Φα↾P_j (j ≤ m + 1) is computed from five things:
    - h_α(i) = χ(i);
    - π_i(α) = θ*_i;
    - pred_i(α) for i ≤ m, which is ⊆ E(ω_i) ⊆ w_{ω_i} by [O3] F2 (a)'s argument;
    - the block-j values at copy coordinates, which recurse to lower blocks;
    - τ_α on blocks ≤ m + 1;
    - the upper-part values 2·⟨d^j_ζ(α), E^{j−1}_α(ζ)⟩. E is fixed with π(α). The d^j_ζ(α) are values of
      Theorem B's colourings at the top, and p_ν need not decide them, since α ∉ dom p_ν. So the seed is a name.
      It has ≤ 2^{ℵ_m} = ℵ_{m+1} possible values.
  - The constraints that (IK) puts on those τ-values come from arms in blocks B_{m″} with m″ + 2 ≤ m + 1. All of
    them are placed before stage ω_m. Elsewhere take the least allowed value.
- (e) pred_m(α) ⊆ E(ω_m) ⊆ w_ν, and by 3C.2 (b) pred_m(x) ∩ w_ν = pred_m(α). So pred_m(α) is an initial segment of
  pred_m(x), and h_x(m) ≥ h_α(m) = χ(m). Go through the coordinates ζ of block m + 1.
  - ζ < χ(m): ξ^x_ζ = ξ^α_ζ ∈ pred_m(α), and e^m_x = e^m_α there. So the point is coherent and agreement is inherited
    from block m.
  - ζ = χ(m): one point.
  - χ(m) < ζ ≤ h_x(m): an odd value against an even one.
  - ζ > h_x(m): both values come from upper parts, so agreement needs E^m_x(ζ) = E^m_α(ζ). By [O3] F2 (c) this
    forces ζ ≤ min(β, θ*). ∎

*Effect on [O3] F5.* F5 restricted W(ν) to vertices ≤ x_ν. That restriction depends on the arm and on the vertices
in (w_ν, x_ν). (IK) removes that part, and W′(ν) is decided at stage ν. F5's referee point (vertices w_μ,
μ ∈ B_{m+1}) concerned unrestricted preimages. W′(ν) has none, since every preimage in it is intersected with w_ν.

### 3C.4 The ◇-reduction

*Setting.*
- The fusion of [G] §8.8 for Φ^{π,τ}, with F4 and (IK), run in the ground L[K] (or W_η) with P × R. The SCP
  parameter x contains ċ, u̇, the partition ⟨T_a⟩ and the ◇-sequences (referee, F2).
- For m ≥ 1 and a task a = (m, κ, β), let T_a ⊆ B_m ∩ cof(ω) be the stationary set of its stages. This is (Stat)
  of [O3] F4, a SKETCH.
- 2^{ℵ_m} = ℵ_{m+1}, and cf ω = ω ≠ ω_m = cf ℵ_m for m ≥ 1. So [Sh922] gives ◇(T_a). Fix the ◁-least
  ◇(T_a)-sequence ⟨S^a_ν : ν ∈ T_a⟩ and put it into the SCP parameter x.

*Coding.*
- During block m, define an injection ε: ⋃_ν W′(ν) → ω_{m+1}:
  - ε[W′(0)] ⊆ ω_m;
  - ε[W′(μ + 1) ∖ W′(μ)] ⊆ [ω_m · (μ + 1), ω_m · (μ + 2));
  - unions at limits, using the continuity of W′.
- ε↾W′(ν) is fixed at stage ν. On the club C_ε = {ν : ω_m · ν = ν}, ε[W′(ν)] = ran ε ∩ ν.
- A function g with dom g ⊆ ⋃W′ and values in ω1 is coded as ĝ = {⟨ε(p), g(p)⟩ : p ∈ dom g} ⊆ ω_{m+1}. Here
  ⟨·, ·⟩: ω_{m+1} × ω1 → ω_{m+1} is a pairing with ⟨δ, γ⟩ < ν ⟺ δ < ν for ν in a club C_⟨⟩.
- At stage ν, g_ν is the function on W′(ν) decoded from S^a_ν. It is undefined if S^a_ν does not code a total
  function on W′(ν).

*Liveness.* For ν ∈ T_a with a = (m, κ, β), and for g: W′(ν) → ω1, let A_{ν,a,g} be the set of h_v↾I_m for which
some r ≤ p_ν and some v with w_ν <_{m+1} v ≤ γ_r satisfy

  r ⊩ ċ(v) = κ ∧ π_m(v) = β ∧ u̇_v↾M(v) = g↾M(v).

The match domain M(v) ⊆ W′(ν) has two forms:
- *full-domain form*: M(v) = W′(ν);
- *window form*: add "w_ν ⊴ v" to the requirement, and let M(v) = M̂(v) be v's τ-free window (3C.3 (d)). It
  contains the exact window, and it is computed from the seed.

*Fix (window form).* The seed's values Φα↾(P_{≤m} ∪ K_1) form a function on a set of size ≤ ℵ_m that is fixed
before the fusion. Code the pair (Φα↾(P_{≤m} ∪ K_1), f↾W′(ν)) by ε as well, in place of f↾W′(ν) alone. ◇(T_a)
then guesses both at once. At a correct ν, the window of a candidate v is computed from the guessed Φα-part and
from v's own data, which p_ν and r decide. The proof of Theorem 3C.4 goes through verbatim: r′ decides
Φα↾(P_{≤m} ∪ K_1), and the code of the pair lies in L[K]. With late θ* (3C.7 (a)), replace K_1 by ν ∩ P_{m+1}
throughout, since ε codes a domain that increases continuously with ν.

**LIVE(ν, a, g)** means: A_{ν,a,g} is large-min-C cofinal on I_m.

*Modified capture clause at ν ∈ T_a.*
- If g_ν is defined and LIVE(ν, a, g_ν) holds, run [G] §8.8's colour-task clause with A_{ν,a,g_ν} in place of A.
  That is: take the least ζ ∈ B_m with t_ζ ∈ A_{ν,a,g_ν} (SCP_ω (e)), take the ◁-least r and x_ν, and then do the
  domain step.
- Otherwise run §8.8's clause unchanged.

A_{ν,a,g_ν} lies in M′^{(m+1)}: it is definable from p_ν, w_ν, ċ, u̇, the task, S^a_ν and ε↾W′(ν). A guessed arm
is in particular an arm for the task (κ, β), so all of [G] 8.8's verification survives.

**Theorem 3C.4 (◇ reduces (RL^π) to liveness) [PROVED modulo [G] §8.8, [O3] F4 (Stat) and (Sp) (PROVED in 3E.1,
3E.2), Lemma 3C.3 and [Sh922]].** Let r be the top condition of the modified fusion, and let r′ ≤ r decide ċ(α) = κ and
u̇_α = f. Suppose that for some m ≥ max(1, n_0(κ)) and some β ∈ N(θ*_m), with a = (m, κ, β):

  (LIVE_f) the set of ν ∈ T_a at which LIVE(ν, a, f↾W′(ν)) fails is non-stationary.

Then r′ forces a targeted match at α. Consequently, suppose that every such r′, below densely many fusion tops,
satisfies (LIVE_f) for some m and β. Then ⊩_{P×R} (RL^π), and by Lemma 3C.1 the fixed rows (z, T^H, 𝒲) form a Row
winning strategy in 𝔊^{T,W}_{ℵ_ω} in V*.

*Proof.*
- f ∈ L[K], because P × R adds no sequences of length ≤ ℵ_ω, and ε ∈ L[K]. So the code F of f↾⋃W′ lies in L[K],
  and by ◇(T_a) the set G_f = {ν ∈ T_a : S^a_ν = F ∩ ν} is stationary.
- G_f ∩ C_ε ∩ C_⟨⟩ ∩ C_m ∩ Lim is stationary. Take ν in it at which LIVE(ν, a, f↾W′(ν)) holds. One exists, since
  the failures form a non-stationary set.
- At this ν, F ∩ ν codes exactly f↾W′(ν), because ε[W′(ν)] = ran ε ∩ ν and the pairing respects ν. So
  g_ν = f↾W′(ν), LIVE(ν, a, g_ν) holds, and the modified clause ran. It produced x_ν with
  p_{ν+1} ⊩ ċ(x_ν) = κ ∧ π_m(x_ν) = β ∧ u̇_{x_ν}↾M(x_ν) = f↾M(x_ν).
- As in [G] 8.8 (verification, *the star*): {x_ν, α} ∈ H, lev = m + 1, and the free values are adjacent. So the pair
  is targeted, and |J| ≤ ℵ_m < η, so it is dangerous.
- J_{x_ν α} ⊆ M(x_ν), by 3C.3 (b) in the full-domain form and by 3C.3 (d) in the window form. Since r′ ≤ p_{ν+1},
  r′ forces u_{x_ν}↾J = f↾J = u_α↾J and k_{x_ν} = κ = k_α. That is a targeted match.
- For the consequence: density gives ⊩ (RL^π), and Lemma 3C.1 (a) gives no faulty move. For fixed rows, (RL^π)
  together with no faults is a Row winning strategy ([O3] F1, P2). ∎

*Scope.*
- No Row move depends on υ or σ; only the fusion's choices react.
- The guesses come from ◇ in the ground, which [Sh922] gives from GCH alone. So the argument runs in W_η of 𝔻4 as
  well, given [G] 8.15's check of §8.8 there. The conclusion is then exactly [AUD] O1, and [AUD] (a)'s transfer
  applies.
- Reading σ is not used. ◇ already handles every P × R-name for (k, u) at once. This is the names problem behind
  [O3] F5: u_α is decided only by some r′ ≤ r, and r has to work for every r′.
- Late θ* ([F11] I1) fits, but not verbatim. K_1 depends on θ*, so the domain must be changed as in 3C.7 (a) (referee,
  F2). The tasks must cover all β. (LIVE_f) refers to f, which r′ decides after θ*.

### 3C.5 Liveness: what holds, what fails, what is open

**Proposition 3C.5 [(a), (b), (c), (e) PROVED; (d) OPEN].**
- **(a) What the top gives.** Fix ν. The pair (r′, α) witnesses that (κ, f↾W′(ν)) is realised below p_ν, in the
  <_{m+1}-cone of w_ν, with π_m = θ*_m, and with the min-C bounds only for SCP's fixed g. At limit ν it is also
  realised in the ⊴-cone (3C.2 (c)). LIVE needs more: the free value β ∈ N(θ*), and large-min-C cofinality.
  - In [G] 8.6 the transfer from θ* to β is Lemma 8.7 plus stability (Lemma 8.8), for ℵ_m labels.
  - Here the colours are (label, pattern) pairs on an ℵ_m-set, and there are ℵ_{m+1} of them. Lemma 8.7 fails with
    ℵ_{m+1} colours: take V(θ) = {θ}.
  - The patterns at stage ν are not known before the fusion, because W′(ν) is built by it. So they cannot be
    stabilised in advance.
- **(b) The uniform π-coding refutes full-domain liveness.** For j ≥ 1 let ι_j: ω_{j+1} → ω1^{ω_j} be injective
  (GCH). Let Opponent play u_v(c, ξ) = ι_j(π_j(v))(ζ) whenever ξ ∈ P_j is the coordinate ζ < ω_j, j ≥ 1 and c < v,
  and anything elsewhere. Then:
  - In every fusion as above, for every m ≥ 1, β ≠ θ*_m, ν ≥ 1 and κ, LIVE(ν, (m, κ, β), u_α↾W′(ν)) fails in the
    full-domain form.
  - The same holds for Ô(w_ν) in place of W′(ν), whenever its first factor is nonempty.
  - This holds whether θ* is fixed before the fusion or chosen late ([F11] I1).

  *Proof.* ρ(w_0, α) = 0 by the walk formula, since C_α ∩ w_0 = ∅. So w_0 ∈ E(ν). Also P_m ⊆ Y′(ν), so
  {w_0} × P_m ⊆ W′(ν). A candidate v with π_m(v) = β has u_v(w_0, ·)↾P_m = ι_m(β). This differs from
  ι_m(θ*_m) = u_α(w_0, ·)↾P_m, since ι_m is injective. So A_{ν,a,g} = ∅. For Ô, use any c_0 in its first factor in
  place of w_0. Nothing here depends on when θ* is chosen. ∎
  - This is [G] 8.14 (b)'s coding made uniform in the first coordinate. 8.14 (b) gives its scope as "sets fixed in
    advance; it does not reach a map α ↦ T_α". The uniform version does reach every top-dependent domain that
    contains a block row {c} × P_m at the capture level, in particular W′(ν) and Ô(w_ν).
  - It is an assignment in V* (π ∈ V*), so it is a legitimate test for (RL^π). I do not claim that such an Opponent
    avoids all matches.
- **(c) What the coding leaves: window liveness.** A match at a ⊴-arm x with π_m(x) = β needs u_x = u_α only on
  J_{xα} = J¹ × A.
  - Against the coding Opponent this means: J¹ = ∅, or A ∩ P_j ⊆ agree(ι_j(π_j(x)), ι_j(π_j(α))) for every j ≥ 1
    with π_j(x) ≠ π_j(α).
  - For j < m, Row folds ⟨π_j(v)⟩_{j<m} into the labels. These have ≤ ℵ_m values, so they are still labels of
    level m. Same-label arms then have π_j(x) = π_j(α) for all j < m.
  - The conditions at j = m, and at the blocks j > m that the seed propagates into, remain. By 3C.3 (e), the part in
    block m + 1 beyond the propagation is at most the interval (h_x(m), min(β, θ*)] plus one point.
- **(d) OPEN.**
  - (i) *The ⊴-capture:* ⊴-arms with the required label, free value and heights at the task stages. Its naive form
    is impossible (PROVED):
    - ⊴-stability at the stable node y*_m would need y*_m ⊴ w_ν, that is, y*_m ∈ C_{w_ν} = {w_μ : μ < ν}. This fails,
      since y*_m < w_0.
    - Suppose instead the limit rule is replaced by ⊴-unions. In [G] 8.8's order (the staircase below w_0, then the
      fusion), C_α would then contain every level-m stabilisation chain (each of length ω_{m+1}) and the fusion
      chain. By 3C.2 (f) its order type would be ≥ ℵ_ω + ℵ_ω > ℵ_ω, which Def 5.0 forbids.
    - What is left is to stabilise inside the fusion, along its own limit nodes, which form a ⊴-chain by 3C.2 (c).
  - (ii) *Window-LIVE*, in the form of (c).
- **(e) [F11] I2's refined stability sets are not monotone [PROVED].** Let V_t(β, ζ) require a witness v with
  ρ̄(y, v) ≤ ζ, where y is the node of t. Suppose y <_{m+1} y′, ρ̄(y, y′) > ζ, and v is a witness for y′ with
  ρ̄(y′, v) ≤ ζ. Then ρ̄(y, v) = ρ̄(y, y′) > ζ: by (2.4) (b), (c) for ρ̄, since ρ̄(y, y′) > ρ̄(y′, v). So a witness for
  the larger triple is not a witness for the smaller one.
  - *Counterexample to monotonicity (referee, F3).* Take the labelling ċ(v) = k_1 if ρ̄(y, v) > ζ, and k_0
    otherwise. This is legitimate, since y is a fixed ordinal. Every witness for y′ then has label k_1, and every
    witness for y has label k_0. So k_1 ∈ V_{t′}(β, ζ) ∖ V_t(β, ζ), as soon as some realizer v has
    ρ̄(y′, v) ≤ ζ. An attach above y′ gives such a v when ζ ≥ ω1. Hence V_{t′} ⊄ V_t, and the monotonicity on
    which Lemma 8.8 rests fails.
  - This confirms the risk [F11] I2 names ("uniformity"). I2 needs an order on triples that keeps the ρ̄-distance to
    the root bounded. Along chains of length > ζ, that distance grows: ρ(y_ξ, y_λ) ≥ ξ at limits.
  - ⊴ is the extreme case. The incoherent zone is empty, not merely pinned, and the cost moves into (d)(i).

### 3C.6 On "choose the top's ρ-data after the arms", and shared coordinates

- The top's ρ-data on w_ν are fixed by {w_μ : μ ≤ ν} when the arms of stage ν are chosen (3C.3 (c)). After the arms,
  only the top's R-data can still be chosen: τ_α, τ′_α, and π(α) in [F11] I1's late form. So old-layer coherence
  cannot come from the top. 3C.2′ gets it from the arms' ladders instead (w_ν ⊴ x).
- **Remark 3C.6 (fixed shared coordinates cannot be killed) [PROVED from [G] Remark 8.2 (i)].** Let F be a fixed
  set of coordinates with |F| ≤ ℵ_k, and let a capture at a level m > k work for every labelling.
  - Opponent may fold τ_v↾F and τ′_v↾F into the labels, at a cost of ℵ0^{ℵ_k} ≤ ℵ_{k+1} values.
  - Same-label arms then have τ_x↾F = τ_α↾F, so no relational kill is possible at F.
  - For top-dependent shared sets, such as the old layer E(ν), no such folding is available. But each old point is
    shared by ℵ_{m+1} arms, so one top value cannot avoid all of their values (HEURISTIC). This is why 3C.2′ makes
    the old layer coherent rather than killing it.
- *Answer to the brief's task (2).*
  - Guessing along the chain works with fixed rows and without σ (Theorem 3C.4).
  - "Keep the guessed colour live" is false in its natural full-domain form, against a π-coding Opponent, even with
    late θ* (3C.5 (b)).
  - The remaining form, window-LIVE, needs ⊴-arms so that the window is computable at stage ν, and then the
    condition of 3C.5 (c).
  - The old-layer attack through ρ-data is void for ⊴-arms (3C.2′). The attack that survives reads π_m on block P_m
    and beyond: it is [G] 8.14 (b) in uniform form, and [F11] I3's echo is a special case.

### 3C.7 FABLE11 I1 + I2 as the main line; the overlap with [G] 8.14 (b)

*Inputs.*
- [G] Lemma 8.17, Lemma 8.17A (Club-χ) and Corollary 8.17B are refereed there (Referees 5–6). So θ*_m can be chosen
  after the fusion, inside any club D_m of L[K], with β_m ∈ D_m ∩ N(θ*_m) ∩ θ*_m. This is [F11] I1.
- [G] 8.14 (b): the π-coding of u↾T_j kills the fixed-T count.

**(a) Theorem 3C.4 with a late free value [PROVED modulo the inputs of Theorem 3C.4 and [G] 8.17B].** Make the
following changes. Everything else in 3C.3 and 3C.4 is verbatim *for the full-domain form*. For the window form,
use the τ-free window M̂ of 3C.3 (d), and let ◇ guess the seed Φα↾(P_{≤m} ∪ (ν ∩ P_{m+1})). It depends on θ*_i
through E^i_α, but r′ decides it, so ◇ guesses its true value (referee, F4; see the *Fix (window form)* in 3C.4).
- *Block m + 1 of the domain.* In Y′(ν), replace K_1 = max(h_α(m), θ*)+1, which now depends on θ*, by
  Y′^{(m+1)}(ν) := ν: the block-(m+1) coordinates below ν.
- *Side condition on candidates.* In A_{ν,a,g}, add the condition "h_v(m) < ν". The heights that SCP's (e) and
  large-min-C cofinality constrain are h_v↾I_m, and I_m ⊆ [m + 1, ω) ([G] 8.8, "Edges"). So the new condition
  touches a coordinate that they leave free.
- *Stages.* Let T_a ⊆ (max(β, χ(m)), ω_{m+1}) for a = (m, κ, β).
- *Tasks.* Tasks run over all β, as in [G] 8.17B (1).

*Why 3C.3 (b) survives.* Go through block m + 1 as in 3C.3 (e), now for arbitrary arms.
- Coordinates ζ ≤ min(h_x(m), χ(m)) are copy coordinates.
- Between the two heights, parity separates the values.
- Above both heights, agreement forces ζ ≤ min(β, θ*) ([O3] F2 (c)).

So the block-(m+1) part of J_{xα} lies in max(h_x(m), χ(m), β) + 1 ⊆ ν. This set does not mention θ*. The top
witness of 3C.5 (a) satisfies the side condition, since h_α(m) = χ(m) < ν.

*What the late value adds to 3C.4.* (LIVE_f) is evaluated at β = β_m ∈ D_m, for any clubs D_m fixed after the
fusion. Nothing else changes.

**(b) The late value does not escape 8.14 (b) [PROVED: 3C.5 (b)].**
- The uniform π-coding makes full-domain LIVE fail for every β ≠ θ*, at every stage. This holds whenever θ* is
  chosen, and for every top-dependent domain that contains one block row {c} × P_m.
- So my line is hit by [G] 8.14 (b) in the full-domain form. I do not duplicate the guess agent's per-top /
  σ-dependent attack on it.
- What survives on my side is window-LIVE, 3C.5 (c): the pattern has to agree only on J_{xα} = J¹ × A.
- Against the coding Opponent, a match at a ⊴-arm x needs one of two things:
  - J¹ = ∅; or
  - A ∩ P_m ⊆ agree(ι_m(β), ι_m(θ*)), together with the same condition in the blocks that the seed reaches.
- Coordination: this is [G] 8.14 (b) with T_j replaced by the actual window. I record it here as the interface with
  GUESS §8.14. Whoever attacks 8.14 (b) with top-dependent targets needs exactly this condition.

**(c) A Fodor count: climbing domains cannot be escaped by choosing β in a club [PROVED].** Suppose each stage of
the fusion captures at most ℵ_m arms. Let S be the set of β < ω_{m+1} for which some arm with π_m = β is captured
at a stage ν < β. Then S is non-stationary.

*Proof.* Otherwise ν(β) := the least such stage is regressive on S. By Fodor it is constant, say ν_0, on a
stationary S′ ⊆ S. Stage ν_0 would then capture |S′| = ℵ_{m+1} arms, which is impossible. ∎

*Use.* Let b(ν) < ω_{m+1} be a bound computed from the domain at stage ν, such as sup Ω_m[W′(ν)] for a static tag
Ω_m in [F11] I3's echo. Suppose a defence needs β ≥ b(ν) at the arm's stage ν, and b(ν) > ν at every capture
stage (referee, F5). "On a club" is not enough: b(ν) = sup(C ∩ (ν + 1)) for a club C is a counterexample.
- Then the defence can work only for β ∈ S ∪ (non-stationary), because for β ∉ S every arm with π_m = β comes from
  a stage ν ≥ β, where b(ν) > ν ≥ β. (With only b(ν) ≥ ν, the single case ν = β = b(ν) is left. Stage β can
  serve the task β, so the strict form is needed.)
- So no club D_m of 8.17B avoids the failure.
- Hence late θ* (I1) helps against such tags only if the windows' tag bound does *not* climb with ν, that is, only
  together with a pinning as in I2.
- Whether the real windows climb is the opp agent's I3 test. I only prove the count.

**(d) I2 (pinning): where it stands.**
- *Fable's refinement is not monotone* [PROVED, 3C.5 (e)]. Restate it with ρ: if ρ(y, y′) > ζ and ρ̄(y′, v) ≤ ζ,
  then ρ(y′, v) ≤ ζ, so ρ(y, v) = ρ(y, y′) (LIT-ρ (b), (c)). Hence ρ̄(y, v) ≥ ρ(y, v) > ζ, since ρ̄ ≥ 2^ρ ≥ ρ. A
  witness for y′ is therefore not a witness for y.
- *A monotone replacement* [PROVED]. Write y ⪯ v iff ρ(c, v) = ρ(c, y) and ρ̄(c, v) = ρ̄(c, y) for all c < y.
  - ⪯ is transitive.
  - If y ⊴ v, then y ⪯ v (3C.2 (b)).
  - If y = min C_v, then y ⪯ v and ρ(y, v) = 0. Proof: for c < y, min(C_v ∖ c) = y and C_v ∩ (c + 1) = ∅. So
    ρ(c, v) = max(0, ρ(c, y)), and ρ̄ reads ρ only at points ≤ c.
  - Corollary 3C.2′ holds for every arm x with w_ν ⪯ x: its proof uses only 3C.2 (b).
  - Define V^⪯_y(β) as the labels with a realizer v such that y ⪯ v. If y ⪯ y′, then V^⪯_{y′}(β) ⊆ V^⪯_y(β), by
    transitivity. So these sets are monotone, which I2's sets are not.
- *Where ⪯ breaks: limits* [PROVED]. Let C_{y_δ} = {y_ξ : ξ < δ}, where each y_ξ has the minimum of its own ladder
  as its predecessor. For c < y_ξ the walk gives ρ(c, y_δ) ≥ tp(C_{y_δ} ∩ c) = ξ′, where ξ′ is least with
  y_{ξ′} > c. So ρ(c, y_δ) ≠ ρ(c, y_{ξ′}) whenever ρ(c, y_{ξ′}) < ξ′. Limits need ⊴ ladders instead, and ⊴ ladders
  accumulate order type, and with it ρ(y, y′) = otp(C_y) (3C.2 (d)). This leaves the <_{m+1}-cone only once
  otp(C_y) ≥ ω_{m+1}. A level-m chain whose nodes all have otp < ω_{m+1} stays inside the cone; see §3C.8 (c) for the
  version inside the fusion. So stabilising the monotone sets V^⪯ (or V^⊴) along a chain of length ω_{m+1} is the
  OPEN core of the ⪯/⊴-capture.
- *The link to the fusion is free* [PROVED].
  - For limit ν, C_{w_ν} = {w_μ : μ < ν} has minimum w_0. So w_0 ⪯ w_ν for every limit ν, and w_ν ⊴ α. (A successor
    w_{ν+1} comes from an attach at x_ν, with min C = x_ν.)
  - Hence y ⪯ w_0 implies y ⪯ w_ν and y ⪯ α, for every limit ν. Limits are all that the capture stages use.
  - So the only gap is at the staircase, between the stable nodes y*_m and w_0, and in the capture of arms with
    w_ν ⪯ x (for example, min C_x = w_ν).
  - The naive obstruction 3C.2 (f) concerns ⊴-unions only. It does not apply to the min-form.
- *Status of I2 on this line:* **REFUTED (fifth session)**: by [O5] Proposition S and, independently, by 3D.2 (e)
  (no same-label ⪯-arm is H-adjacent to the top against the early-split label ℓ). Former text: HOPE, with the precise target: **⪯-stability plus ⪯-capture**, that is, (PS_m) and
  SCP (e) with "y ⪯ v" added to the witness clause. If both hold, then:
  - every arm has an empty incoherent zone;
  - windows are computable at the stage (3C.3 (d));
  - the ρ-data attack is void (3C.2′);
  - what remains is window-LIVE, (b) above.
- *The min-form is killed by a label [PROVED].* Let the Opponent fold c(v) := otp(C_{min C_v}) into his labels.
  This costs ≤ |ℵ_ω + 1| = η values, so the labels stay ≤ η-valued.
  - An arm at stage ν in min-form, min C_x = w_ν, has c(x) = otp(C_{w_ν}) = ν.
  - The top has c(α) = otp(C_{w_0}), since min C_α = w_0.
  - So same-label *literal* min-form arms (min C_x = w_ν, ν a limit) come from at most one stage.
  - *Scope (referee 2).* Two-step min-form arms escape this label. Take C_z = {w_ν} ∪ (a fresh ω-sequence) and
    min C_x = z. Then w_ν ⪯ z ⪯ x and c(x) = ω at every stage, and these arms have C_x ∩ (w_ν + 1) = ∅.
  - The Opponent repairs the label by folding the finite sequence of order types along the min-chain
    v → min C_v → ⋯. This costs η^{<ω} = η values. The arm's chain passes through w_ν, so it is longer than the
    top's and the labels differ.
  - Mixed ⊴/min arms are not classified. So it is *not* proved that the ⪯-capture must use the ⊴-form. The ⊴-form,
    where C_x ∩ (w_ν + 1) = C_α ∩ (w_ν + 1), is only the natural candidate.
- *Whether a P-data label also separates ⊴-arms from the top* [HEURISTIC: I expect not]. Row chooses the tail
  C_x ∖ (w_ν + 1) order-isomorphic to C_α ∖ (w_ν + 1), with the same pattern of cofinalities at accumulation points.
  This is part of the OPEN ⊴-capture.

**(e) [F11] I4's first test, for ⊴-arms [PROVED: 3C.3 (e)].**
- Block m + 1 contributes to the window only through three sources:
  - propagation from block m;
  - the point χ(m);
  - the interval (h_x(m), min(β, θ*)].
- Block m is Theorem B's unconstrained part A_{≤m}, of size up to ℵ_m. Cutting it below ℵ_m needs tags in the
  upper parts of blocks ≤ m.
- Adding such tags keeps (W) [PROVED].
  - The count of 3C.1 (b) treats A_{≤i} as arbitrary.
  - Above the heights, the blocks j > i separate by d whatever the tags are.
- Whether the top can then kill these coordinates is a question about a fixed shared set F = P_m of size ℵ_m at
  task m. Folding τ↾P_m costs ℵ_{m+1} label values, beyond task m's capacity. So Remark 3C.6 does not forbid it, but
  partial foldings (for example τ↾ω_{m−1}) do apply. I leave this OPEN. It is the "two below" question ([O3] Q4) in
  the top-dependent form.

### 3C.8 OPP4's crux E5 from Row's side (coordinator, about 15:48)

*Source:* [O4] = p1175opp/OPP4.md (G1, G2, R1–R4, Proposition M, Remark M′, E3–E6).
- [O4] G1 is 3C.2 (b) in the form "w ∈ acc C_a". [O4] Proposition M is Corollary 3C.2′ for all walk-determined
  replies.
- E5 asks: after late θ*, can the top's ω-valued R-data, fixed before ċ(α) is decided, clean one designated arm for
  each of the ≤ ℵ_m relevant tasks at the shared old points?

**(a) The counting conflict in E5 disappears under a uniform cleaning rule [PROVED modulo F4's (Sp), as in 3C.3; for
⊴-arms, where F4 is not needed, PROVED with only the single (IK) value to avoid].** Suppose every captured arm x
over w_ν satisfies the cone property Odd(x, U_x), meaning τ′_x(c) is odd for c ∈ U_x, where U_x ⊆ w_ν is the set of
old points to be cleaned.
- Give the top, at each point c < α, an even value that avoids the at most two values imposed by (IK) and F4 (3C.3
  (a)). This is possible because infinitely many even values remain.
- Then τ′_α(c) ≠ τ′_x(c) for every c ∈ U_x and every arm x. So one choice of the top cleans all arms at once. No
  designated arms are needed, and nothing depends on ċ(α).
- A point c ∈ [w_ν, x_ν) is new for x_ν and old for later arms. Parity is imposed on it only by the later arms, and
  (IK) for x_ν is an inequality that the even choice also satisfies.
- So E5's counting question becomes a **liveness** question. For the right U_x, is the colour realised in the
  parity cone? This is a cone property of the same kind as [O4] R4 (SKETCH there) and as "π_m(v) = β".
- *Caveat* [HEURISTIC]. The top witnesses its label in the *even* cone, not in the odd one. So liveness needs a
  transfer, as for θ* → β.
  - The Opponent resists by letting labels read τ′ at definable points. At such a point the parity cone is empty for
    the top's colour, and U_x must avoid it.
  - (b) shows that he can always do this at one point in the window.
- *Variant (referee 2).* Put [w_ν, x_ν) ∪ (N_x ∩ w_ν) into U_x as well. Then the top can be a fixed even function
  chosen in advance (for example τ′_α ≡ 0), with nothing to avoid. The cost moves into the odd-cone liveness.
- The top's even value at c is fixed only at the end, because later arms' F4 constraints fall inside w_ν
  (3C.3 (d)). This does not affect E5.

**(b) Pinning: cleaning is never complete, and every match contains the A-game [PROVED; no hypothesis].** Write the
realisation rows as z_a(c, ξ) = ⟨F_a(c), Φa(ξ)⟩, where F_a(c) ∈ ω is the whole first component. For the rows of §3C
this is ⟨Φa(ψ_a c), τ′_a(c)⟩, together with any mirrored datum of [O4] R2.
- Let the Opponent fold F_v(0) into his labels, and give vertex 0 a private label, since it has no coordinate
  c = 0 < 0. This costs ω + 1 values. It is Lemma 3.5's trick (the label z_a(0, 0)), applied to the whole row 0.
- Then every same-label pair b < a has F_b(0) = F_a(0). So (0, ξ) ∈ J_{ba} exactly when Φb(ξ) = Φa(ξ), that is,
  J_{ba} ⊇ {0} × A_{ba}, where A_{ba} = agree(Φb, Φa).
- This holds for every pair, not only for ⊴-arms, and for every coding ψ. J_{ba} = J¹ × A_{ba} by 3C.1, and
  0 ∈ J¹.
- The A-game uses the same targets T^H and η-valued labels. Given an A-assignment (k, s), the Opponent plays
  k′ = ⟨k, F(0)⟩ and u(0, ·) = s. Any targeted match for (k′, u) is then a targeted A-match (referee 2).
- *Consequence.* Write s_v := u_v(0, ·): D → ω1. Every targeted match of a folded-label pair requires
  s_b↾A_{ba} = s_a↾A_{ba}. So (RL^π) implies that Row wins the **A-game**: the reply layer played on the rows Φ
  themselves, with windows A_{ba}, labels k and replies s.
- Folding ℵ_k first-coordinate points (cost ℵ_{k+1} label values) gives the A-game with ω1^{ℵ_k}-valued replies,
  possibly a stronger Opponent. I use only the single point 0, which is enough for the necessity direction.
- Cleaning (a) can therefore, at best, reduce (RL^π) to the A-game. At ⊴-arms, where all walk data agree (3C.2′),
  this is also what is left after the ρ-data attack.
- For π-reading replies, s_v↾P_j = g_j(π_j(v)), the A-game is [G] 8.14 (b) with T_j replaced by A_{ba} ∩ P_j. That part
  of E5 therefore belongs to the guess agent's line, and I do not duplicate it.
- The first version of this item had the pinned point c*_v = the least c with ψ_v(c) ∈ P_0 ∪ P_1, under a coding
  hypothesis (H). Folding F_v(0) makes (H) unnecessary.

**(c) ⊴-stabilisation inside the fusion: what the obstruction leaves [SKETCH; REFUTED as a route to window-LIVE
by 3D.2′ (b), fifth session].** This is for the R4 / F5 liveness gap.
- Put V^⊴_y(β) := the labels k such that the heights of realizers v with y ⊴ v, π_m(v) = β and label k form a
  large-min-C cofinal set.
  - y ⊴ y′ implies V^⊴_{y′} ⊆ V^⊴_y, by 3C.2 (a).
  - Pairwise ⊴-chains have ⊴-upper bounds at limits, *provided* s = sup y_ξ is fresh (above γ_p) or already
    carries the ladder ⋃(C_{y_ξ} ∪ {y_ξ}), and otp ≤ ℵ_ω (Def 5.0). Any upper bound z has s ∈ acc C_z or s = z, so
    coherence forces C_s (referee 2). In the fusion, s is new.
  - A level-m chain of length < ω_{m+1}, started at a node with otp(C) < ω_{m+1} and with every successor tail of
    otp < ω_{m+1} (as with 3C.2 (e)'s ω-tails), stays in the <_{m+1}-cone. At limit nodes ρ(y, y′) = otp(C_y) <
    ω_{m+1} (3C.2 (d), regularity of ω_{m+1}). At successor nodes ρ = 1 (referee 2).
- The obstruction of 3C.5 (d)(i) is that the stable node must be ⊴-below every w_ν. It disappears if the level-m
  stabilisation is run *inside* the fusion, at the start of block B_m, along the fusion's own nodes:
  - the limit nodes are pairwise ⊴ (3C.2 (c));
  - a successor node may be taken ⊴-above the previous limit node, with C_{w_{μ+1}} = C_{w_μ} ∪ {w_μ} ∪ {x_μ} ∪
    (a fresh ω-sequence).
    - The level computation needs only ρ(x_μ, w_{μ+1}) < ω_{m+1}.
    - This ladder gives ρ(x_μ, w_{μ+1}) = max(μ + 1, ρ(w_μ, x_μ)). This is F4's (Sp) formula, and it equals μ + 1
      only for ⊴-arms.
    - It is < ω_{m+1}, since μ ∈ B_m and the arm lies in w_μ's <_{m+1}-cone (referee 2: the first version said "μ + 1"
      outright).
    - *Cost.* The ladder breaks 3C.3's standing assumption ρ(x_ν, w_{ν+1}) = 0, min C_{w_{ν+1}} = x_ν, so 3C.3 and
      [O3] F2 must be rechecked against it. Also, w_{μ+1} is ⊴ no later w_ν.
- Two things are missing:
  - [G] Lemma 8.8's parametrised argument (ℵ_{m+1} maps β ↦ V(β)) run along this chain;
  - the SCP parameter x must contain V^m, which is now determined inside the fusion rather than before it. So SCP_ω
    has to be applied block by block.
- Neither is checked. If both hold, then ⊴-arms are live for the true colour, and with (a) and late θ* the old layer
  reduces to the A-game of (b).

**(d) Summary of E5 from Row's side.**
- Counting: removed by (a).
- Pinned rows: reduced to the A-game (b), which is the guess agent's 8.14 (b) line when replies read π.
- Walk data: void at ⊴-arms.
- Echo at pinned points: bounded, and beaten by late θ* ([O4] E4).
- Remaining for Row: parity-cone liveness and ⊴-stabilisation inside the fusion (c).
- *How Row would win the A-game against π-coding* [HEURISTIC].
  - Row folds π_j for j < m into the colours (≤ ℵ_m values at task m), so π_j(x) = π_j(α) there.
  - Uniform parity kills the rest of A ∩ P_{≥2}: copy-clause tags, and upper-part tags, which keep (W) by 3C.7 (e).
  - Row folds the replies s on the coordinates where the Opponent's labels force τ-agreement (ℵ_{k+1} values for a
    forced set of size ℵ_k, at tasks m ≥ k + 1).
  - Two obstacles remain.
    - (i) Parity-cone liveness, as in (a).
    - (ii) Label classes whose forced τ-agreement set has size > ℵ_m. Row's late choice of τ_α determines which
      class the top falls into, and this is the same transfer problem as (i).
  - So, on Row's side, E5 and the A-game both reduce to one transfer: from the top's cone (even parity, π_m = θ*) to
    an arm's cone (odd parity, π_m = β, w_ν ⊴ x), for the Opponent's labels.

## 3D. Fifth session: the ⊴-stabilisation is refuted; an exact-window reduction; what remains (1 Jan 2027, after 16:07)

*Task (coordinator, about 16:07).* Make the ⊴-stabilisation inside the fusion (3C.8 (c)) PROVED, so that the
colour kept live in the top's cone transfers to an arm's ⊴-cone; then say exactly what remains for ⊩ (RL^π).
*Inputs received during the session:*
- [F12] = p1175ideas/IDEAS-FABLE12.md: O2/O3 (the shift attack, (Stat-agree)) and I5/R1 (parity, EH(ω_m, ω)).
  Received about 16:20.
- [O5] = p1175opp/OPP5.md: Proposition S, Lemmas W, Z, Z2, Z3–Z5, and (R-Z). Received about 16:55. The proof of
  3D.2 below was found before [O5] was read, and it does not use [O5].

*Sources.* [G] §§8.6–8.8, 8.17–8.17B, 8.19; [LABEL] = LABEL.md §0, §3 (SCP_ω and its proof), 4.3, 4.4;
p1175N2/SINGULAR.md Cor 5.2 (the definition of H); p1175N2/NOTK.md 7.1 (N_δ).

*Conventions.*
- As in §3C. pred_i(v) = {c < v : ρ(c, v) < ω_i} is a chain, and these chains form a tree ([F] 4.1 (i)): if
  c ∈ pred_i(v), then pred_i(v) ∩ c = pred_i(c). Let p_ξ(v) be the ξ-th element of pred_1(v), for
  ξ < ht_1(v) = h_v(1) < ω_2.
- u < v are H-adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for every i ≥ lev(u, v) (SINGULAR Cor 5.2). For β < δ,
  {β, δ} ∈ G^{(i)} iff β ∈ N^{(i)}_δ = {β ∈ C_δ : min C_β > sup(C_δ ∩ β) ≥ min C_δ} (NOTK 7.1).
- *The fusion* means [G] §8.8 (U2) or [G] 8.17B, with or without the changes of §3C: the top rule (IK), F4, the
  ◇-modified capture clause of 3C.4, and late θ*. None of these changes touches the function tasks or the limit
  ladders C_{w_λ} = {w_μ : μ < λ}, and those are all that 3D.2 uses.

### 3D.0 Results

- **3D.1** Why Lemma 8.8 cannot run along the ⊴-cone (PROVED). A node ⊴-below the top whose ladder has order type
  ≥ ω_{m+1} leaves no level-(m+1) neighbour of the top above it. Stage-wise stability would need min-C thresholds
  chosen after SCP_ω, above the top's own (remark).
- **3D.2** The early-split label (PROVED). There is an ℵ_2-valued labelling ℓ, read off ρ, the heights and C⃗, with
  two properties.
  - No ⪯-arm over a limit stage node w_ν with ν > ζ* is a same-label H-neighbour of the top. This covers the
    ⊴-arms and the min-form arms, and ζ* < ω_1 is a fixed countable stage.
  - Every same-label H-neighbour x with w_{ζ*} ∈ pred_{j+1}(x) (j + 1 ≥ lev(x, α)), for example every (U2)-arm at a
    stage of B_m (m ≥ 1), splits from the top in T_1 below w_{ζ*}.

  So window-LIVE fails for ⊴-arms at every stage of T_a, and **3C.8 (c) is refuted, not merely unproved**.
  3C.7 (d)'s ⪯-target falls too. [O5] Proposition S refutes it by another route.
- **3D.3** Exact-window form of Theorem 3C.4 (PROVED modulo the inputs of 3C.4). ◇ guesses the top's row and its
  reply on W′(ν). Then ⊩ (RL^π) follows from window-liveness of ordinary (U2)-arms, with no ⊴ requirement.
- **3D.4** FABLE12.
  - Parity cannot be transferred by a chromatic choice on parity or on "differ everywhere" (PROVED).
  - The shift attack is a π-reading rule. On the π-rows' E it bites at exactly one coordinate (PROVED).
- **3D.5** What remains for ⊩ (RL^π): **more than the π-reading replies of [G] 8.14 (b)**. The list is sufficient for
  this route. Necessity is PROVED only for the A-game part (pinning, for every reply); the other items are needed by
  this route, not shown necessary in general (referee 3).
- **3D.6** Relation to [O5].
  - 3D.2 combined with [O5] Corollary Z5 leaves no same-label tagged H-neighbour in [O5]'s forced-⊴ cases.
  - (R-Z) gets nothing from 3C.8 (c).
  - Row's counter (α) of [O5] must avoid the early-split points.

### 3D.1 Order type along ⊴, and thresholds

**Lemma 3D.1 [PROVED from the walk formula].** Let y ⊴ v. Then ρ(x, v) ≥ otp(C_y) + 1 for every x with y < x < v.
Hence, if y ⊴ α and otp(C_y) ≥ ω_{m+1}, no x ∈ (y, α) has lev(x, α) ≤ m + 1.

*Proof.* C_v ∩ (y + 1) = C_y ∪ {y}, so tp(C_v ∩ x) ≥ otp(C_y) + 1 for x > y, and tp(C_v ∩ x) is a term of the walk
formula for ρ(x, v). ∎

*Use.*
- Lemma 8.8 stabilises ℵ_{m+1} maps with a chain of length ω_{m+1}, and ℵ_{m+1} is exactly its capacity ([G] 8.8,
  remarks).
- For the ⊴-sets V^⊴_y(β) of 3C.8 (c), monotonicity needs the chain's nodes to be pairwise ⊴. After ω_{m+1} steps
  the node reached then has otp(C) ≥ ω_{m+1} (3C.2 (f)).
- For that node to serve the capture, it must be ⊴-below the capture nodes w_ν, and hence ⊴-below α (3C.2 (a),
  (c)). Lemma 3D.1 then leaves no level-(m+1) arm above it.
- So no single node can be ⊴-stable for every β by Lemma 8.8's method. This sharpens 3C.5 (d)(i) from "before w_0"
  to "anywhere below α".

**Remark 3D.1′ (thresholds) [the facts PROVED; the conclusion HEURISTIC, made exact in 3D.2].** Only *stage-wise*
stability is left: at stage ν, stabilise V^⊴(β) only for β < ν. These are ℵ_m maps, a chain of length < ω_{m+1}
suffices, and otp stays below ω_{m+1}. This would run along a fusion whose nodes are pairwise ⊴.
- The capture set must be large-min-C cofinal. So stability is needed against triples with arbitrarily large
  thresholds g′ ([LABEL] 4.4, colour task). The stabilising moves therefore raise thresholds inside the fusion,
  after SCP_ω has been applied.
- The top witnesses its colour only below its own min-C, min C^{(i)}_{χ(i)} = t_0(i), which is fixed at SCP's
  stage 0 (proof of [LABEL] 3.1 (b)). [LABEL] §0: "all min-C thresholds are then known. Only then we build one
  diagonal top."
- So the top does not witness at stage-wise stable triples. 3D.2 turns this gap into a labelling that defeats every
  ⪯-arm.

### 3D.2 The early-split label

**Definition.** For a vertex v and j ≥ 1, let ξ_j(v) be the least ξ < ht_1(v) with

  min C^{(j+1)}_{h_v(j+1)} < h_{p_ξ(v)}(j + 1),

and ξ_j(v) = ω_2 if there is none. Put ℓ(v) = ⟨ξ_j(v) : j ≥ 1⟩ ∈ (ω_2 + 1)^ω.
- ℓ has at most ℵ_2^{ℵ_0} = ℵ_2 values (GCH, cf ω_2 > ω). Coded into ω_2, it is a labelling of level 2.
- It is defined from ρ, the heights and C⃗ alone. So it lies in L[K][G_P] ⊆ V* and reads no R-data.
- The Opponent may fold it into any labelling k′ as ⟨ℓ, k′⟩, of level max(2, n_0(k′)). The replies are arbitrary.

**Proposition 3D.2 [PROVED modulo [LABEL] 3.1 with its proof (steps 2 and 5, the verification, (d)), [LABEL] 4.3,
4.4 and [G] §8.8].** Fix the fusion, with top α. Let j ≥ 1.
- (a) ξ_j(α) < ω_2. Put y_j := p_{ξ_j(α)}(α) and δ_j := h_{y_j}(j + 1). Then y_j < w_{ω_1},
  δ_j > t_0(j + 1) = min C^{(j+1)}_{χ(j+1)}, and δ_j ∈ M′^{(1)}.
- (b) Let x satisfy ℓ(x) = ℓ(α) and y_j ∈ pred_1(x). Then min C^{(j+1)}_{h_x(j+1)} < δ_j. If moreover x < α and x is
  H-adjacent to α with lev(x, α) ≤ j + 1, then h_x(j + 1) ≤ t^*_j := min(C^{(j+1)}_{χ(j+1)} ∖ δ_j).
- (c) There is a limit ζ* < ω_1 such that, for every j ≥ 1, y_j < w_{ζ*}, w_{ζ*} <_1 α and
  h_{w_{ζ*}}(j + 1) > t^*_j.
- (d) Let x < α satisfy ℓ(x) = ℓ(α), be H-adjacent to α with lev(x, α) ≤ j + 1, and have
  w_{ζ*} ∈ pred_{j+1}(x). Then y_j ∉ pred_1(x). Hence pred_1(x) ∩ pred_1(α) ⊆ y_j. So x splits from α in T_1 below
  w_{ζ*}, and every c ∈ pred_1(α) with y_j ≤ c < x has ρ(c, x) ≥ ω_1 > ρ(c, α).
- (e) For a limit ν > ζ*, no x < α with w_ν ⪯ x is a same-ℓ H-neighbour of α. In particular no ⊴-arm (w_ν ⊴ x) and no
  min-form arm (min C_x = w_ν) of 3C.7 (d) or 3C.8 (c) is one.

*Proof.*
- (a) By SCP_ω (d), ⟨t_0⟩ ∈ M′^{(1)}, and t_0 ∈ ∏_{i≥1} ω_{i+1} ⊆ X.
  - So t_0 is the function task of some stage ζ_0 ∈ B_0, and h_{w_{ζ_0+1}}(i) > t_0(i) for all i ≥ 1 ([LABEL]
    4.4, function task).
  - By [LABEL] 4.3 (b), ρ(w_{ζ_0+1}, α) < ω_1, so w_{ζ_0+1} ∈ pred_1(α). So ξ_j(α) is at most the position of
    w_{ζ_0+1} in pred_1(α), which is < ht_1(α) = χ(1) < ω_2. Also y_j ≤ w_{ζ_0+1}.
  - δ_j > t_0(j + 1) by the definition of ξ_j. That min C_{χ(i)} = t_0(i) is part of the proof of [LABEL] 3.1 (b).
  - For δ_j ∈ M′^{(1)}, let ν_0 = ζ_0 + ω < ω_1. Then pred_1(α) ∩ w_{ν_0} = pred_1(w_{ν_0}) ([LABEL] 4.3 (c),
    proof), and this set contains w_{ζ_0+1}. So y_j is the first element of the chain pred_1(w_{ν_0}) whose
    (j+1)-height exceeds t_0(j + 1). It is definable from p_{ν_0}, t_0 and j, which lie in the elementary M′^{(1)}.
- (b) pred_1 is a tree, and y_j ∈ pred_1(x) ∩ pred_1(α).
  - So pred_1(x) ∩ y_j = pred_1(y_j) = pred_1(α) ∩ y_j, and y_j has the same position ξ := ht_1(y_j) = ξ_j(α) in
    both chains: p_ξ(x) = y_j.
  - ℓ(x) = ℓ(α) gives ξ_j(x) = ξ. By the definition of ξ_j, min C_{h_x(j+1)} < h_{y_j}(j + 1) = δ_j.
  - Now let x < α, {x, α} ∈ H and j + 1 ≥ lev(x, α). Then x <_{j+1} α, so h_x(j + 1) < h_α(j + 1) = χ(j + 1)
    (SINGULAR (a)), and H-adjacency at coordinate j + 1 gives h_x(j + 1) ∈ N_{χ(j+1)}. So
    sup(C_{χ(j+1)} ∩ h_x(j+1)) < min C_{h_x(j+1)} < δ_j.
  - t^*_j exists: δ_j < h_α(j + 1) = χ(j + 1), because y_j <_1 α, hence y_j <_{j+1} α; and C_{χ(j+1)} is unbounded
    in χ(j + 1).
  - If h_x(j + 1) > t^*_j, then t^*_j ∈ C_{χ(j+1)} ∩ h_x(j + 1) and t^*_j ≥ δ_j. That contradicts the previous
    inequality.
- (c) Fix j.
  - δ_j ∈ M′^{(1)} ∩ Ord = M^{(1)} ∩ Ord ([LABEL] 3.1, verification). In the construction of SCP_ω, the function f
    with f(j + 1) = δ_j and 0 elsewhere lies in M^{(1)}. So it is the task of some stage ζ ∈ B_0 ∖ {0}, by the
    bookkeeping, where stage 0 is skipped harmlessly.
  - There, step 2 makes top(r)(j + 1) > δ_j. Step 5 gives t_ζ(j + 1) = top(r)(j + 1) + ω. Step 4 does not act on an
    f-task. And t_ζ(j + 1) ∈ C_{χ(j+1)} ((c), proof). So t^*_j ≤ t_ζ(j + 1).
  - By SCP_ω (d), t_ζ ∈ M′^{(1)} ∩ X. So t_ζ is the function task of some stage ζ_j ∈ B_0 of the fusion, and
    h_{w_{ζ_j+1}}(i) > t_ζ(i) for all i ≥ 1.
  - Let ζ* be a limit < ω_1 above ζ_0 + 1 and above every ζ_j + 1. By [LABEL] 4.3 (b), ρ(w_μ, w_{ζ*}) < ω_1 for
    μ < ζ*, and ρ(w_{ζ*}, α) < ω_1. So w_{ζ_j+1} <_{j+1} w_{ζ*}, and
    h_{w_{ζ*}}(j + 1) > h_{w_{ζ_j+1}}(j + 1) > t^*_j (SINGULAR, heights increase along <_i). Also w_{ζ*} <_1 α,
    and y_j ≤ w_{ζ_0+1} < w_{ζ*}.
- (d) w_{ζ*} ∈ pred_{j+1}(x) gives h_x(j + 1) > h_{w_{ζ*}}(j + 1) > t^*_j. So by (b), y_j ∉ pred_1(x). Suppose some
  c ∈ pred_1(x) ∩ pred_1(α) had c ≥ y_j. Then c > y_j, and y_j ∈ pred_1(α) ∩ c = pred_1(c) = pred_1(x) ∩ c. That is
  a contradiction.
- (e) Let x < α with w_ν ⪯ x, where ν > ζ* is a limit. Suppose x is a same-ℓ H-neighbour of α, and put
  j := max(1, lev(x, α) − 1).
  - By 3C.2 (c), w_ν ⊴ α. So ρ(c, x) = ρ(c, w_ν) = ρ(c, α) for c < w_ν, and pred_i(x) ∩ w_ν = pred_i(α) ∩ w_ν for
    every i.
  - y_j and w_{ζ*} lie in pred_1(α) ∩ w_ν. So both lie in pred_1(x) ⊆ pred_{j+1}(x). This contradicts (d). ∎

*Remarks.*
- *A weak form that does not use steps 2 and 5 of SCP's proof* (it still uses (a), hence min C_{χ(i)} = t_0(i) and
  SCP (d); referee 3). In place of (c), use h_α(j + 1) = χ(j + 1) =
  sup_{μ<ω_{j+1}} h_{w_μ}(j + 1) ([LABEL] 4.3 (c)) and t^*_j < χ(j + 1). This gives μ_j < ω_{j+1} with
  h_{w_{μ_j}}(j + 1) > t^*_j, and so (e) at level j + 1 for every limit ν > max(μ_j, ζ_0 + 1). The exceptions form a bounded
  subset of B_j, which already suffices for 3D.2′ (a), whose stage sets are stationary.
- *Why the top falls.*
  - The top's heights are SCP's χ(i), and min C_{χ(i)} is SCP's first point t_0(i). So it lies below the heights
    of nodes built in block B_0.
  - Every late H-neighbour x has h_x(i) ∈ N_{χ(i)} far up the ladder C_{χ(i)}, so its min-C datum is late.
  - ℓ compares that datum with the heights along the T_1-chain. An arm that shares the top's T_1-chain through the
    early node y_j inherits the top's comparison point, and the comparison then separates it from the top.
- *Variants.*
  - Reading pred_i (positions < ω_{i+1}) instead of pred_1 forces early splitting in T_i, at a label cost of
    ℵ_{i+1}.
  - The ladder form, with the ξ-th element of C_v for ξ < ω_1, is ℵ_1-valued. It kills the ⊴-arms of the (U2)
    fusion, where C_α = {w_μ}.
- *No conflict with [G] 8.6 or 8.9 (c).*
  - (U2)'s arms satisfy w_ν <_{m+1} x_ν, and their ladders come from the capture witness. ℓ(x_ν) is computed along
    x_ν's own T_1-chain. By (d), that chain must split from α's below w_{ζ*}.
  - Stability at t*_m supplies realizers of ℓ(α) with large min-C. Their own T_1-chains reach high enough nodes.
  - (d) shows that this splitting is *forced*.

*Scope (referee 3).* The proof uses SCP_ω's block-B_0 internals (SCP (d) for λ < ω_1, the B_0 bookkeeping). By [G]
8.15 (a), W_η of 𝔻4 has neither. So 3D.2 and 3D.2′ are PROVED for the L[K] fusions only; in W_η they are open
(3C.4's scope claim for W_η is unaffected, but its window form is refuted only in L[K]). [Update, sixth session: lifted. 3E.3 (c) supplies the B_0 internals from
[TOWER] 4.3's proof, so 3D.2 and 3D.2′ hold in W_η[P^η × R^η] too; referee A checked this item by item.]

**Corollary 3D.2′ [PROVED from 3D.2].** Let the Opponent's labelling fold ℓ.
- (a) Window-LIVE for ⊴-arms (3C.4, window form) fails at every limit ν ∈ T_a (m ≥ 1, so ν ≥ ω_1 > ζ*). "Fails (LIVE_f)" presupposes that T_a is
  stationary, which is (Stat) (PROVED in 3E.1).
  - The same-label realizers v with w_ν ⊴ v have y_m ∈ pred_1(v), so min C_{h_v(m+1)} < δ_m by the first part of
    3D.2 (b).
  - Hence, for f with f(m + 1) = δ_m, no element of A_{ν,a,g} exceeds f in the min-C sense.
  - So (LIVE_f) of Theorem 3C.4 fails in the window form.
- (b) No stabilisation step can repair this. The best that stability can give is that A^⊴ is large-min-C cofinal,
  and (a) rules that out. So 3C.8 (c), the ⊴-stabilisation inside the fusion, is refuted as a route to
  window-LIVE. 3C.7 (d)'s target "⪯-stability plus ⪯-capture" falls for the same reason, by (e).
  ([O5] Proposition S refutes the latter by another route, folding the min-chain length.)
- (c) Corollary 3C.2′ (the arm reads the old layer as the top does) stays true. But it holds only at arms that
  cannot match.
  - Take any same-ℓ H-neighbour x at a stage ν ∈ B_m (m ≥ 1, so that every w_μ with μ < ω_1 lies below x), for
    example a (U2)-arm. Then w_{ζ*} <_{m+1} w_ν <_{m+1} x, by
    [LABEL] 4.3 (b) and LIT-ρ (b).
  - So the ℵ_1 nodes w_μ (ζ* ≤ μ < ω_1) lie in pred_1(α) ∖ pred_1(x), by 3D.2 (d), and ρ(w_μ, x) ≠ ρ(w_μ, α).
  - The old layer of every matching arm is therefore WD-incoherent at ℵ_1 or more points. This is forced by a
    label, whatever the rows are.
- (d) In 3C.8 (d), the summary line "walk data: void at ⊴-arms" no longer applies to any arm that can match.

### 3D.3 The exact-window form of Theorem 3C.4

*Change.* Let ◇(T_a) guess the pair (z_α↾W′(ν), u_α↾W′(ν)), coded by ε as in 3C.4. The values z_α(p) are natural
numbers and the values u_α(p) are < ω1. W′(ν) is fixed at stage ν (3C.3 (c)). For a guess (z, g), let the match
domain of a candidate v be

  M_z(v) := {p ∈ W′(ν) : z_v(p) = z(p)}.

LIVE^ex(ν, a, z, g) says: the set of h_v↾I_m for which some r ≤ p_ν and some v with w_ν <_{m+1} v ≤ γ_r satisfy
the following is large-min-C cofinal on I_m:
- r decides z_v↾W′(ν);
- r ⊩ ċ(v) = κ ∧ π_m(v) = β ∧ u̇_v↾M_z(v) = g↾M_z(v).

The capture clause uses this set, exactly as in 3C.4.

**Theorem 3D.3 [PROVED modulo the inputs of Theorem 3C.4: [G] §8.8, [O3] F4 (Stat) and (Sp), Lemma 3C.3 (b) and
[Sh922]].** Let r′ be as in Theorem 3C.4, deciding in addition the whole row z_α. Suppose that some
m ≥ max(1, n_0(κ)) and some β ∈ N(θ*_m), with a = (m, κ, β), satisfy

  (LIVE^ex_f) the set of ν ∈ T_a at which LIVE^ex(ν, a, (z_α, f)↾W′(ν)) fails is non-stationary.

Then r′ forces a targeted match at α. The same holds with late θ*, using the changes of 3C.7 (a): Y′^{(m+1)}(ν) = ν,
the side condition h_v(m) < ν, and T_a ⊆ (max(β, χ(m)), ω_{m+1}).

*Proof.* As for Theorem 3C.4, with these changes.
- The coded object F is the ε-code of (z_α, u_α)↾⋃_ν W′(ν). It lies in L[K], since P × R adds no sequences of
  length ≤ ℵ_ω. So ◇(T_a) guesses it at stationarily many ν, and in particular at such ν inside the clubs used in
  3C.4.
- At such a ν the guess is (z_α, u_α)↾W′(ν). So M_{z_α}(v) = J_{vα} ∩ W′(ν) for every candidate v.
- For the arm x_ν captured there, J_{x_ν α} ⊆ W′(ν) by 3C.3 (b). So M(x_ν) = J_{x_ν α}, and
  p_{ν+1} ⊩ u̇_{x_ν}↾J = f↾J = u_α↾J.
- *Circularity.* The top's R-values τ_α, τ′_α (and θ* in the late form) are fixed after the fusion and depend on
  the arms. ◇ guesses the final values, which r′ decides, and that is all the argument uses. ∎

*Remarks.*
- No ⊴ is needed. The window is the exact one, computed from the guessed top row. This supersedes the τ-free window
  M̂ of 3C.3 (d) and the seed fix of 3C.4.
- The uniform π-coding of 3C.5 (b) refutes only matching on all of W′(ν). Against exact windows it becomes [G]
  8.14 (b) with T_j replaced by the window, as in 3C.5 (c).
- 3D.2 does not touch Theorem 3D.3. Its candidates are (U2)-arms, with w_ν <_{m+1} v and no prefix condition. It
  does, however, change the old layer that they bring (3D.2′ (c)).
- The price: 3C.3 (b) needs F4's spacing (Sp) at non-⊴ arms. The ⊴-arms were the only ones that avoided it, and
  they are now useless.

### 3D.4 FABLE12 (coordinator, about 16:20)

**(a) Parity cannot be transferred by a chromatic choice on parity [PROVED; [F12] I5/R1's remark].** Let U ≠ ∅ and
u_0 ∈ U.
- The graph on ω^U with edges "differ at every point of U" is properly coloured by t ↦ t(u_0), with ω colours.
  Parity classes form K_2.
- So Lemma 8.7 or 8.17 cannot pick the top's tag class from stable sets of tag classes under either relation.
- This agrees with 3C.8 (a). Its uniform rule makes no choice: the top is even and the arms are odd. The transfer
  from the even cone to the odd cone is a *liveness* statement, and it is now part of LIVE^ex, as the cone property
  "τ′_v odd on U_v" (3D.5 (R1.2)).
- *[F12]'s alternative* [HOPE, not checked]. Choose the top's tag function late, as θ* is chosen, by a chromatic
  choice on EH(ω_m, ω), if that graph is full. The tags are R-data of the top, so a late choice is available as in
  8.17B.
  - But Lemma 8.8 would have to stabilise one set per tag function on a set U fixed before the staircase, while the
    old layer is built by the fusion.
  - Tags on relative coordinates (positions ψ_v(c) ∈ η) rather than absolute ones might arrange this. Not pursued.

**(b) The shift attack and (Stat-agree) [the computation PROVED; the rest a remark].**
- The shift replies g(β)(ζ) = ⟨e(β)(F_n ζ)⟩_n are a π-reading rule in the sense of [G] 8.19C, with g_t(β) read off
  e(β) at the points F_n(t). So they fall in the family that 3D.5 leaves to the guess agent.
- *On the π-rows' E.* Let β < θ be G^{(m)}-adjacent. Then agree(E^m_β, E^m_θ) = β + 1, whose maximum is β.
  - The shift with F_0(ζ) = ζ + 1 gives ⟨E_v(ζ), E_v(ζ + 1)⟩. At ζ = β this is ⟨0, c_{β+1}(β) + 1⟩ for β and
    ⟨0, 0⟩ for θ.
  - So it separates at exactly one coordinate of block m + 1's upper part: ζ = min(β, θ*), the right endpoint of the
    interval (h_x(m), min(β, θ*)] of 3C.3 (e).
  - Against the shift, a match therefore also needs that coordinate to lie outside A_{xα}, that is,
    d^{m+1}_{min(β,θ*)}(x) ≠ d^{m+1}_{min(β,θ*)}(α) (or min(β, θ*) below both heights), or J¹ = ∅. Pinning rules out J¹ = ∅.
- With [G] 8.19E's E′ the agreement set is β itself, which has no maximum when β is a limit. Then the one-step
  shift does not separate. Keeping the agreement sups at closure points of all the F_n is (Stat-agree), a condition
  on E-designs. This session proposes no E-design.
- The ⊴-cone is dead for every label that folds ℓ (3D.2′), so neither FABLE12 point is needed there. Both apply to
  LIVE^ex.

### 3D.5 What remains for ⊩ (RL^π)

After 3D.2 and 3D.3, the route of §3C gives ⊩ (RL^π) from the following, and needs nothing else.
- **(R0) Inputs already marked SKETCH:** [O3] F4's (Stat) and (Sp). [Update, §3E: discharged by 3E.1, 3E.2 and
  Corollary 3E.2′, in L[K] and, by 3E.3, in W_η.] 3D.3 needs (Sp) through 3C.3 (b), since no
  ⊴-arm can match.
- **(R1) LIVE^ex for (U2)-arms** (Theorem 3D.3): realizers in the <_{m+1}-cone with label κ and π_m = β whose
  replies agree with the top's on their exact windows, with only non-stationarily many exceptions. It has three
  parts.
  - **(R1.1) The label transfer θ* → β.** Done by (U2)'s stability and by 8.17B.
  - **(R1.2) Cone properties.** π_m = β, and "τ′_v odd on U_v" for the parity cleaning of 3C.8 (a). By 3D.2′ (c),
    the old layer of every matching arm is incoherent at ℵ_1 or more points. So it must be cleaned, by F4 modulo
    (Sp) or by parity. Parity-cone liveness is a transfer that no chromatic choice supplies (3D.4 (a)). OPEN.
  - **(R1.3) The pattern transfer on the window.** After the kills, the window still contains
    {label-forced first coordinates} × A_{xα}, by pinning (3C.8 (b)). The pattern is ℵ_{m+1}-valued, and no
    stabilisation covers it (3C.5 (a)).
    - For π-reading replies this is [G] 8.14 (b) and 8.19, the guess agent's line. That line includes the ω-valued
      (AD^G_m) that Row needs there, and the shift attack (3D.4 (b)).
    - For replies that read other data of v on the arbitrary blocks ≤ m + 1 of A (heights, C⃗-data, walk data of
      the vertices ξ^v_ζ, which differ between arm and top there), [G] 8.19F leaves the question open, and so do I.
      I have no attack and no proof.
- **The answer to "only the π-reading replies of 8.14 (b), or more?" is: more.**
  - (Sp) is needed.
  - (Sp) or parity-cone liveness (R1.2) is needed, because the early split makes the old layer incoherent. 3D.3
    itself uses F4 with (Sp).
  - (R1.3) is needed for every reply on A, not only the π-reading ones, which are only the known family.
  - *No longer needed:* the ⊴-capture. It is impossible (3D.2), and the exact-window form (3D.3) replaces it.

### 3D.6 Relation to OPP5 (coordinator, about 16:55)

- **Marking.** 3C.7 (d)'s target "⪯-stability plus ⪯-capture" is refuted twice:
  - by [O5] Proposition S, where the labels fold the min-chain length and no ⪯-colour set is ⪯-stable;
  - by 3D.2 (e), where ℓ leaves no same-label ⪯-arm H-adjacent to the top.

  3C.8 (c) is refuted as a route to window-LIVE by 3D.2′ (b). The labels in §3C.7 (d) and §3C.8 (c) are updated to
  say so.
- **Does (R-Z) follow from 3C.8 (c)?** Only vacuously.
  - If 3C.8 (c) held, it would produce ⊴-arms. These are tagged over their stage nodes ([O5] Lemma Z (a): w_ν ∈ acc
    C_x), so the *use* of (R-Z), a tagged capture at limit stages, would follow. (R-Z)'s literal form, stability
    along [LABEL]'s links y*_n → w_0 → w_ν → z′, would not.
  - But 3C.8 (c) fails for every label that folds ℓ. So (R-Z) gets nothing from it, and [O5]'s escape (γ) is closed.
- **3D.2 with [O5] §6 [PROVED from [O5] Corollary Z5 and 3D.2 (e)].** Suppose [O5]'s folds force same-label tagged
  arms to be ⊴-arms, that is, z_α = 1, or κ_N(α) = k < ω with every tail of the capture nodes of size ≥ ℵ_k. If the
  Opponent folds ℓ as well (ℵ_2 · 2 · (ω + 1) = ℵ_2 values), then no same-label tagged arm over a limit ν > ζ* is an
  H-neighbour of α.
- **Escape (α) of [O5]** (ℵ_ω points at which every arm is coherent) is not refuted. But by 3D.2 (d), the points
  of pred_1(α) in [y_j, x) are incoherent for every matching arm, so the set E must avoid them. With the pred_i
  variants, it must also avoid pred_i(α) ∩ [early, x) for every i below the label's level. I do not know whether
  such E exist.
- **Independence.** 3D.2 was found before [O5] was read. It uses neither tags nor min-chains, only the comparison
  between the arm's min-C datum and the heights along its T_1-chain.

## 3E. Sixth session: (Stat) and (Sp) PROVED; the transfer to W_η; (R1.2), FABLE13's test and (Clean_m) (1 Jan 2027, after 17:13)

*Task (coordinator, about 17:12).*
- (1) Make [O3] F4's (Stat) and (Sp) PROVED, first for the L[K] fusions. Then say exactly what transfers to
  W_η[P^η × R^η] in 𝔻4, whose SCP lacks the B_0 internals: find a substitute or state the gap.
- (2) (R1.2): cone liveness for (U2)-arms whose old layer is incoherent at ℵ_1 or more points, via F4 + (Sp). If
  parity is the only way, say exactly which transfer is missing.
- (R1.3) is not mine.

*Added at about 17:25.*
- [F13] = p1175ideas/IDEAS-FABLE13.md, refereed in p1175ideas/review/REFEREE-FABLE13.md.
  - (a) Run [F13]'s one-hour test.
  - (b) Attack (Clean_m) from Row's side, for example [F13] I6's second free value with a shifted (Diff).
    Test it against [G] 8.21E (capacity), and against the fact that the ψ-maps are defined at η, after A(θ).

*Sources.*
- [O3] §F and its referee record P9.
- [G] §§8.6, 8.8, 8.15, 8.21A–F.
- [LABEL] 3.1 (the proof included) and §4.
- [TOWER] = ../../p1175h/notes/TOWER.md, Theorem 4.3 with its proof.
- [F13] I1–I6 and REFEREE-FABLE13.

### 3E.1 (Stat): a stationary set of stages for every task

**Lemma 3E.1 [PROVED modulo [LABEL] 3.1 (a), (d), [LABEL] 4.3 (b), [G] §8.8 with Lemma 8.8.0 (c), Solovay's partition
theorem, and [Sh922] with GCH for (v); referee A].** Take the fusion of
[G] §8.8 (U2), with or without the changes of §§3C–3D (F4, (IK), the ◇-clause of 3C.4 or 3D.3, late θ*), and
replace its bookkeeping by the one below. Then every step of [LABEL] 4.4 and [G] §8.8 that uses the bookkeeping
still goes through. Moreover:
- **(Stat)** For every m ≥ 1 and every triple a = (m, k, β) with k < ω_m and β < ω_{m+1}, there is a stationary
  T_a ⊆ B_m ∩ cof(ω) such that a is the task of every stage in T_a.
- The T_a are pairwise disjoint, and ⟨T_a⟩_a is definable from the parameter ◁ of x.

*Bookkeeping (in L[K]; all choices ◁-least).*
- For m ≥ 1, B_m ∩ cof(ω) is stationary in ω_{m+1}, being cof(ω) ∩ ω_{m+1} minus a bounded set. Let
  ⟨S^m_γ : γ < ω_{m+1}⟩ partition it into pairwise disjoint stationary sets (Solovay). Let ι_m be a bijection from
  ω_{m+1} onto the set of triples (m, k, β), of size ℵ_{m+1}. Put T_{ι_m(γ)} := S^m_γ.
- Let B*_0 = B_0 and B*_m = B_m ∖ cof(ω) for m ≥ 1. B*_m contains every successor ordinal of B_m, so it has order
  type ω_{m+1}. Let o_m: B*_m → ω_{m+1} be its collapse. Then o_m(ν) ≤ ν.
- The task at a stage ν of B_m:
  - if m ≥ 1 and ν ∈ S^m_γ, the task is ι_m(γ);
  - if ν ∈ B*_m, write π(o_m(ν)) = (ξ, β), with π Gödel's pairing on ω_{m+1}. The task is e′_ξ(β) if
    β < ω_{b(ξ)+1}, and void otherwise. Here e′_ξ: ω_{b(ξ)+1} → M′_ξ ∩ X is [LABEL] 4.4's surjection, and
    ξ ≤ o_m(ν) ≤ ν.

*Proof.*
- (i) **Every element of M′^{(m+1)} ∩ X is the task of some stage of B*_m.**
  - Let a ∈ M′^{(m+1)} ∩ X. Then a ∈ M′_ξ for some ξ < ω_{m+1}, and a = e′_ξ(β) for some β < ω_{b(ξ)+1}.
  - The pair (ξ, β) is π(o) for some o < ω_{m+1}, and the stage o_m⁻¹(o) ∈ B*_m has task a.
  - This is the one property of the old bookkeeping that [LABEL] 4.4 and [G] §8.8 use outside (U3):
    - the heights: every ξ ∈ M′^{(i)} ∩ ω_{i+1} gives a function task in some M′_η with η < ω_i, and that task is
      handled at a stage of B*_{b(η)} ⊆ ω_i;
    - [LABEL]'s colour tasks (n, k);
    - the B_0 stages, which are unchanged.
- (ii) **Membership in M′.** The task at a stage ν < λ is definable from ⟨M′_η : η ≤ ν⟩ and from ◁ ∈ x. This is
  because ξ ≤ ν, and the S^m and ι_m are ◁-least. So [LABEL] 4.4's regularity argument for
  p_λ ∈ M′^{(b(λ)+1)} is unchanged: ⟨p_ν : ν < λ⟩ is definable from ⟨M′_η : η ≤ λ⟩, ⟨t_ζ : ζ < ζ*⟩ and x.
  - At a stage of T_a the task is an ordinal triple. It lies in M′_ν because ω_{m+1} ⊆ M′_ν ([G] §8.8).
- (iii) **(U3) is replaced by (Stat).** Let a be the star's task (m, κ, β_m).
  - At every ν ∈ T_a, [G] §8.8's colour-task clause runs. ν ∈ B_m, and the clause does not care whether ν is a
    limit: p_ν is the limit condition, and y*_m <_{m+1} w_ν by [LABEL] 4.3 (b).
  - It gives an arm x_ν ∈ (w_ν, w_{ν+1}). So the star has the ℵ_{m+1} pairwise distinct arms x_ν (ν ∈ T_a).
- (iv) **Stationarity survives to V*.** P × R adds no subset of ω_{m+1} (Lemma 8.8.0 (c)), so every club of V* lies
  in L[K].
- (v) **◇(T_a).** T_a ⊆ cof(ω), and cf ℵ_m = ω_m ≠ ω for m ≥ 1. So [Sh922] gives ◇(T_a) from GCH, as 3C.4
  assumes. The ◁-least ◇(T_a)-sequences are definable from ◁.
- (vi) **Late θ*.** 3D.3 uses T_a ∖ (max(β, χ(m)) + 1), which is still stationary. ∎

*Use.* This is (Stat) as 3C.4, 3D.3, 3D.2′ (a) and [O3] F4's conclusion use it. [O3]'s bookkeeping remark ("keep
the successor stages for the rest") is the B*_m clause.

### 3E.2 (Sp): the spacing club, and F4 in full

*Setting.* Take the fusion of 3E.1 for Φ^{π,τ}, with top α and final P-part r^P, before τ_α and τ′_α are set.
- For m ≥ 1, let Cap_m be the set of stages ν ∈ B_m at which an (m, k, β)-clause of [G] §8.8, or its ◇-variant
  (3C.4, 3D.3), produced an arm x_ν. For these, r ⊩ π_m(x_ν) = β puts x_ν into dom r^R with all of its data
  (Corollary 8.8′).
  - [LABEL]'s (n, k)-clause arms are not included, since their witness need not put x_ν into the R-domain
    (referee A).
  - To include them, add x_ν to the R-domain in the domain step, which is harmless since x_ν < w_{ν+1}.
- Put f_m(ν) := ρ̄(x_ν, α) for ν ∈ Cap_m.
- N_x and N̄_x are as in [O3] F2. For x = x_ν:
  - N_x = {c < x : ν ≤ ρ(c, α) ≤ ρ(x, α)};
  - N̄_x = {ξ ≤ x : ν ≤ ρ̄(ξ, α) ≤ ρ̄(x, α)}.

**Lemma 3E.2 [PROVED modulo LIT-ρ (a)–(c), [F] 4.1 (iii), [LABEL] 4.3, [O3] F2, F3, Lemma 3E.1, rule (IK) of 3C.3,
and Fodor's lemma in V* (by Lemma 8.8.0 (c)); referee A].**
- (a) For ν ∈ Cap_m, ν + 1 ≤ ρ(x_ν, α) ≤ ρ̄(x_ν, α) < ω_{m+1}.
- (b) C_m := {δ < ω_{m+1} : δ is a limit, and f_m(ν) < δ for every ν ∈ Cap_m ∩ δ} is a club of ω_{m+1}. It lies in
  L[K], and it is a club in V*.
- (c) Let ν < ν′ lie in Cap_m with ν′ ∈ C_m. Then the intervals [ν, f_m(ν)] and [ν′, f_m(ν′)] are disjoint. So
  N̄_{x_ν} ∩ N̄_{x_ν′} = ∅ and N_{x_ν} ∩ N_{x_ν′} = ∅. For ν ∈ Cap_m and ν′ ∈ Cap_{m′} with m ≠ m′, the same holds
  without the club.
- (d) Let Cap^C := ⋃_{m≥1}(Cap_m ∩ C_m). Each vertex ξ < α lies in N̄_x for at most one arm x = x_ν with
  ν ∈ Cap^C, and each c < α lies in N_x for at most one such arm.
- (e) **Legality of the top rule.** The top rule sets F4's kills for the arms at stages in Cap^C, together with
  (IK), and with the even choice of 3C.8 (a) if that is used. For each pair (j, ζ), τ_α(j, ζ) has to avoid at most
  two values:
  - at most one from F4, namely from the unique arm x with ν ∈ Cap^C, j ≥ m_x + 2 and ξ^α_ζ ∈ N̄_x;
  - at most one from (IK), namely from the unique ν with ξ^α_ζ ∈ [w_ν, x_ν].

  The same holds for τ′_α(c). So the rule can be met, for example with the least allowed value, or the least
  allowed even value.
- (f) **[O3] F4's conclusion.** For the star's task a = (m, κ, β_m), S′ := T_a ∩ C_m is stationary. For ν ∈ S′,
  J_{x_ν α} ⊆ W(ν) ([O3] F3). Every transversal of ⟨J_{x_ν α} : ν ∈ S′⟩ has a fibre of size ℵ_{m+1}.

*Proof.*
- (a)
  - ρ(x_ν, α) ≥ ν + 1 is [LABEL] 4.3 (d). ρ ≤ 2^ρ ≤ ρ̄ holds by the formula for ρ̄ (3C.2).
  - ρ(x_ν, α) ≤ max(ρ(x_ν, w_{ν+1}), ρ(w_{ν+1}, α)) = ρ(w_{ν+1}, α), by LIT-ρ (b) and ρ(x_ν, w_{ν+1}) = 0. This
    is < ω_{m+1} by 4.3 (b), since ν + 1 < ω_{m+1}.
  - ρ̄(x_ν, α) < ω_{m+1} is [F] 4.1 (iii).
- (b) f_m maps a subset of ω_{m+1} into ω_{m+1}, and ω_{m+1} is regular. So its closure points form a club, and
  intersecting with the limits keeps it club. f_m is computed from r^P, which lies in L[K].
  - (Not needed: f_m(ν) is already decided by p_{ν+1}. By the walk formula, ρ(ξ, α) for ξ < w_{ν+1} reads C_α only
    through {w_μ : μ ≤ ν + 1}, as in 3C.3 (c).)
- (c)
  - Since ν < ν′ ∈ C_m, f_m(ν) < ν′, and the intervals are disjoint.
  - Let ξ ∈ N̄_{x_ν}. Then ρ̄(ξ, α) ∈ [ν, f_m(ν)], so ξ ∉ N̄_{x_ν′}.
  - For N: c ∈ N_{x_ν} gives ρ(c, α) ∈ [ν, ρ(x_ν, α)] ⊆ [ν, f_m(ν)], by (a). Argue as for N̄.
  - If m ≠ m′, the intervals lie in [ω_m, ω_{m+1}) and [ω_{m′}, ω_{m′+1}) by (a), which are disjoint.
- (d) follows from (c).
- (e)
  - F4 kills ξ ∈ N̄_x in block j at the coordinate ζ = ht_{j−1}(ξ), that is, at the ζ with ξ^α_ζ = ξ.
  - N̄_x ⊆ Inc_x ∪ {x} ⊆ pred_{j−1}(x) ∪ {x} ⊆ pred_{j−1}(α), by [O3] F2 (b), because x <_{j−1} α and <_{j−1} is a
    tree order. ht_{j−1} is injective on pred_{j−1}(α) ∪ {α}. So (j, ξ) determines (j, ζ), and conversely.
  - By (d), at most one arm x with stage in Cap^C has ξ ∈ N̄_x.
  - (IK)'s intervals [w_ν, w_{ν+1}) are pairwise disjoint.
  - For τ′_α the same argument uses N_x and [w_ν, x_ν).
  - α lies in no earlier R-domain ([G] §8.8, Top), and every x_ν lies in dom p_{ν+1} with all its data. So the
    top's values can be chosen after the fusion and before ċ(α) is decided, as in [O3] F4.
- (f)
  - S′ is stationary by 3E.1 and (b). At each ν ∈ S′ the star's clause ran (3E.1 (iii)), so S′ ⊆ Cap_m ∩ C_m.
  - By (e) the new layers of x_ν are killed, so [O3] F3 gives J_{x_ν α} ⊆ W(ν).
  - If some J_{x_ν α} (ν ∈ S′) is empty, the family has no transversal at all. Otherwise let ν ↦ q_ν ∈ J_{x_ν α}
    (ν ∈ S′) be a transversal.
  - W(ν) is increasing and continuous (F3), and ν is a limit. So g(ν) := min{ν′ < ν : q_ν ∈ W(ν′)} is regressive
    on S′.
  - By Fodor's lemma, g is constant, equal to some ν_0, on a stationary S‴. Then q_ν ∈ W(ν_0) for ν ∈ S‴.
    |W(ν_0)| ≤ ℵ_m < ℵ_{m+1} = |S‴|, so some point is q_ν for ℵ_{m+1} many ν.
  - Fodor's lemma is applied in V*. It holds there because S′ ∈ L[K] stays stationary (3E.1 (iv)). ∎

**Corollary 3E.2′ [PROVED from 3E.1, 3E.2].** (R0) of 3D.5 is discharged.
- [O3] F4 ("Row wins 𝔖^{0,T}_{CT}") is PROVED modulo [G] 8.6's inputs and [O3] Q2, F3 and Lemma 8.3. Q2 is needed
  only to read the fibre statement as the CT condition.
- Lemma 3C.3 (a), (b) are PROVED modulo [G] §8.8 and [O3] F2. 3E.2 (e) is 3C.3 (a)'s "at most two values".
- Theorems 3C.4 and 3D.3 are PROVED modulo [G] §8.8, 3E.1, 3E.2, Lemma 3C.3 and [Sh922]. No SKETCH input remains.
- Stale labels updated accordingly (referee A): 3C.0, the header of 3C.4, 3D.2′ (a), 3D.5 (R0).
- 3C.3 (a)'s sentence "x_ν ∈ dom p_{ν+1} with all of its data" holds for the (m, k, β)-arms, as in the setting of
  3E.2.

### 3E.3 Transfer to W_η[P^η × R^η] in 𝔻4

**Proposition 3E.3 [PROVED modulo [G] Proposition 8.15 and [TOWER] Theorem 4.3 with its proof as written].** Let
η = ℵ_ω, and let W_η be as in [G] 8.15, with SCP_ω with base 1 from [TOWER] 4.3.
- (a) **3E.1 holds in W_η.**
  - Its proof uses three things from SCP:
    - (a): ⟨M′_η : η ≤ ν⟩ ∈ M′_{ν+1}, M′^{(m+1)} ≺ H(Θ), and ω_{m+1} ⊆ M′_ν on B_m;
    - (d) for the blocks n ≥ 1, through [LABEL] 4.4's regularity argument;
    - that triples lie in M′_ν.

    [G] 8.15 (a)–(c) checks all three in W_η.
  - The new partition touches only blocks m ≥ 1. B_0 = B_pre keeps the old bookkeeping, which 8.15 (b) has
    checked.
  - Solovay's theorem is ZFC. ◇(T_a) follows from [Sh922] and GCH in W_η ([TOWER] Lemma 2.4).
  - 3E.1 (iv) and the Fodor step of 3E.2 (f) need that P^η × R^η adds no subset of ω_{m+1} over W_η. This is Lemma
    8.8.0 (c) over W_η, as in [G] 8.15 (d) (referee A).
- (b) **3E.2 holds in W_η.** It uses only LIT-ρ, [LABEL] 4.3, [O3] F2–F3 and the final condition. 8.15 (c)
  provides all of these over W_η. Adding τ-data to R^η leaves its profile unchanged: it is still < λ-closed of size
  λ. So 8.15 (d)'s placement of R^η stands. Hence 3C.3, 3C.4 and 3D.3 hold in W_η[P^η × R^η] with the same inputs.
- (c) **The B_0 internals.** Among the results of §§3C–3E, only Proposition 3D.2 (with 3D.2′ and 3D.6's third
  bullet) uses SCP's block-B_0 internals. The proof of [TOWER] 4.3 supplies each of them at B_pre, with j_0 = 1.
  - min C_{χ(i)} = t_0(i) ("Tops"). t_0 = ṫ_0 is a ground object in M_1, by (I3).
  - Every element of M^{(1)} is the task of some stage of B_pre ∖ {0} ("Bookkeeping").
  - At a B_pre stage ζ whose task is (1, f):
    - step 2 raises to ground tops > f(i) on I_pre = J ∋ j + 1;
    - step 4 is ignored, since b = pre ∉ J;
    - step 5 gives ṫ_ζ = t^d, with t^d(i) = γ(i) + ω > f(i).
  - ṫ_ζ ∈ M_{ζ+1} ⊆ M^{(1)} by (I3), and it is ground. This is the (d) at λ < ω_1 that 3D.2 (a), (c) use. It is
    missing only from the *statement* of [TOWER] 4.3, which is what [G] 8.15 (a) records.
  - t_ζ(i) ∈ C_{χ(i)}, by the ladder rule at λ = ω_i.
  - M′^{(1)} ≺ H(Θ)^{V[G]} and M′^{(1)} ∩ V = M^{(1)} ("Verification", the case M^{(j_0)} with 𝕃 trivial). This
    gives δ_j ∈ M^{(1)}, and the task f ∈ M^{(1)} by M^{(1)} ≺ H(Θ)^V.
  - 3D.2 (a) also needs p_{ν_0} ∈ M′^{(1)} for ν_0 < ω_1. This holds by [G] 8.15 (b), and only because the level-0
    colour tasks are dropped there (referee A).
  - So the proof of 3D.2 runs verbatim in W_η, and **3D.2 and 3D.2′ hold in W_η[P^η × R^η]**. The scope note of
    3D.2 is lifted, modulo [TOWER] 4.3's proof. Row's side is not affected.
- (d) **Nothing else needs B_0.** (Stat), (Sp), (IK), F4, Lemma 3C.1 (W) and Theorem 3D.3 use no capture at B_0.
  The level tags of 3E.4 are P-data, so the same holds for them, given 3E.4. [G] 8.15 (b) already notes that 8.6 uses captures only at m ≥ 1. ∎

### 3E.4 (R1.2): what F4 + (Sp) clean, what the early split forces, and level tags

*Setting.*
- The fusion is as in 3E.1–3E.2, in L[K] or (by 3E.3) in W_η. The rows have the realisation format
  z_a(c, ξ) = ⟨F_a(c), Φa(ξ)⟩ of §3C.
- The arms are (U2)-arms x = x_ν at stages ν ∈ B_m, m ≥ 1. y_m and ζ* are as in 3D.2.

**Proposition 3E.4 [(a)–(c) PROVED modulo 3D.2 (in L[K]; in W_η by 3E.3 (c)), Lemma 3C.1 and [O3] F2].**
- **(a) The early-split points must be cleaned.** Let the Opponent use the following.
  - Labels k′(v) = ⟨ℓ(v), Φv(ξ_0), k(v)⟩, with ξ_0 a fixed coordinate of P_1 and k arbitrary. This has ℵ_2 · ℵ_0
    values on top of those of k.
  - Replies u_v(c, ξ) = ρ(c, v) + 1 if ρ(c, v) < ω_1, and u_v(c, ξ) = 0 otherwise.

  Let x be a same-label H-neighbour of the top α at a stage of B_m. Then a targeted match (x, α) requires
  F_x(c) ≠ F_α(c) for every c ∈ P := pred_1(α) ∩ [y_m, x). The set P contains the ℵ_1 nodes w_μ, ζ* ≤ μ < ω_1.
- **(b) F4 + (Sp) cannot clean P.**
  - P ⊆ E(ω_1) ⊆ E(ν). So P lies in the old layer of every arm at a stage of B_m, and it is the same set for all of
    them, because y_m does not depend on the arm.
  - F4 and (IK) act only on N_x ∪ N̄_x ∪ [w_ν, x_ν], which is disjoint from E(ν) ([O3] F2 (a), (b)).
  - So cleaning P by the top's late choice of τ′_α would have to beat the τ′-values of every arm at the same point.
    Lemma 3E.4′ below gives the exact condition for that.
- **(c) Level tags clean P, with no cone property and no (Sp).** Put lev(c, a) := the least i < ω with
  ρ(c, a) < ω_i (ω_0 = ω). Replace F_a(c) by F^lev_a(c) := ⟨F_a(c), lev(c, a)⟩ ∈ ω. Tag the copy clause the same way:
  R_j(v)(ζ) = 2·⟨R_{j−1}(v)(e_v(ξ)), τ_v(j, ζ), lev(ξ, v)⟩ + 1, with ξ = ξ^v_ζ. Then:
  - (i) every agreement set of the new rows is contained in the old one. So Lemma 3C.1 (W) (covering, with the same
    𝒲_b, and count), [O3] F2–F3, Lemma 3C.3, 3E.2 and Theorem 3D.3 hold verbatim, and pinning (3C.8 (b)) still
    holds;
  - (ii) for the pairs in (a), lev(c, α) ≤ 1 < 2 ≤ lev(c, x) on P (with ω_0 = ω, lev can be 0; referee B), so
    F^lev_x ≠ F^lev_α on P. The necessary
    condition of (a) then holds for every arm and every choice of the top's R-data;
  - (iii) the same holds for the pred_i variants of ℓ (3D.2, remarks). For any split point c ∈ pred_i(α) ∖ pred_i(x)
    with c < x, lev(c, α) ≤ i < lev(c, x). More generally, every first coordinate or copied vertex at which the arm
    and the top see different levels is cleaned;
  - (iv) the tags are computed from ⟨C_γ : γ ≤ a⟩ alone, so they read no R-data and no fusion data. They are
    values, not maps, and they lie within the definability scope of [EHF] Prop 2B.1 (EHFULL.md)
    (referee B).

*Proof.*
- (a)
  - Same labels give ℓ(x) = ℓ(α) and Φx(ξ_0) = Φα(ξ_0), so ξ_0 ∈ A_{xα}.
  - Let c ∈ P. By 3D.2 (d) with j = m (w_{ζ*} <_{m+1} w_ν <_{m+1} x, as in 3D.2′ (c)), ρ(c, x) ≥ ω_1 > ρ(c, α).
    So u_x(c, ξ_0) = 0 ≠ ρ(c, α) + 1 = u_α(c, ξ_0).
  - If F_x(c) = F_α(c), then z_x(c, ξ_0) = z_α(c, ξ_0), so (c, ξ_0) ∈ J_{xα}. The replies then differ on the window,
    and there is no match.
  - P ⊇ {w_μ : ζ* ≤ μ < ω_1}, because y_m < w_{ζ*} and ρ(w_μ, α) < ω_1 ([LABEL] 4.3 (b)).
- (b) c ∈ pred_1(α) has ρ(c, α) < ω_1 ≤ ω_m ≤ ν. For the rest, cite [O3] F2 (a), (b): Δ′_x = E(ν) ⊔ N_x, and
  Inc_x ∪ {x} = Ē(ν) ⊔ N̄_x.
- (c)
  - (i) The new first component determines the old one. The new copy value determines the old one through the
    triple decoder: g(n) = n for even n, and for odd n, with (n − 1)/2 = ⟨a, t, l⟩, g(n) = 2·⟨g(a), t⟩ + 1. This is
    well founded because ⟨a, t, l⟩ ≥ a (referee B), and F3's kills still work. So agreement of the new rows implies
    agreement of the old ones.
    - Covering: 𝒲_b is unchanged.
    - Count: each new J_ba is a subset of an old J_ba, so under GCH there are ≤ ℵ_{i+1}·2^{ℵ_i} = ℵ_{i+1} windows
      per level (referee B).
    - Pinning holds for every row design.
  - (ii) and (iii) restate (a) and 3D.2 (d). (iv): lev(c, a) is read off ρ(c, a). ∎

**Lemma 3E.4′ (top-side cleaning of a shared set) [PROVED; elementary].** Let S ⊆ ω_{m+1} be stationary, let arms
x_ν (ν ∈ S) have values τ′_{x_ν}(q) ∈ ω at the points q of a set Q with |Q| ≤ ℵ_m, and let the top choose
τ′_α↾Q. For q ∈ Q and n < ω put S^q_n := {ν ∈ S : τ′_{x_ν}(q) = n}.
- (i) Suppose every q ∈ Q has some n_q with S^q_{n_q} non-stationary. Then τ′_α(q) := n_q cleans every arm at every
  point of Q, except for the arms at the non-stationary set ⋃_q S^q_{n_q}.
- (ii) Suppose some q ∈ Q has S^q_n stationary for every n. Then every choice of τ′_α leaves a stationary set of
  arms uncleaned at q.

*Proof.* (i) The non-stationary ideal on ω_{m+1} is ℵ_{m+1}-complete, and |Q| ≤ ℵ_m. (ii) Whatever τ′_α(q) = n is,
the arms in S^q_n agree with it at q. ∎

- Theorem 3D.3's ◇ argument finds its stage in a stationary set that nobody controls in advance. So it needs the
  uncleaned set to be non-stationary, which is case (i).
- Case (i) is a **cone property of the arms**, "τ′_v(q) ≠ n_q on Q". Its weakest form, with top τ′_α ≡ 0, is
  "τ′_v ≠ 0 on Q". Parity (3C.8 (a)) is a stronger instance.
- This is [G] 8.21E (capacity) in stationary form: without a cone property the Opponent's arms may cover ω at q.

### 3E.5 (Clean_m) from Row's side: intrinsic readings

*Definition.* A reading of a zone is a map that sends each point of the zone to a coordinate in D_β = β × ω_m, the
domain of the matrix row z^{(m)}_β of [F13] I2. It is *intrinsic* if it depends only on the point, and not on the
vertex v whose row is read. The first component (or the copy value) of v at the point is then paired with
z^{(m)}_{π_m(v)} at that coordinate, and 0 is used when the coordinate is not in D_{π_m(v)}.
- Adding such a component only shrinks agreement, so 3E.4 (c) (i) applies verbatim.
- At a point with intrinsic coordinate j, the arm and the top compare z^{(m)}_β(j) with z^{(m)}_{θ*}(j). So agreement
  there implies j ∈ J_{βθ*}, where J_{βθ*} is the agreement set of the two matrix rows, which is small by [F13] I2.
  The point is then a pull-back point with the *same* map for x and α. It leaves the incoherent zone and joins the
  part that [F13] I4′ and [EHF] treat.

*Setting.* This is W_η[P^η × R^η] with Row's free graph Z_m = H_m and the matrix rows z^{(m)} ([F13] I1–I2;
[EHF] Thm 2.5 for (M)^{club}). θ* is chosen late, on a club D ⊆ C_m ∩ (χ(m), ω_{m+1}) ([F13] I3 (b); C_m is the
transport club of [G] 8.24A), and the claims are for arms with π_m(x) ∈ D (referee B). So β, θ* > χ(m).

**Proposition 3E.5 [(a), (c) PROVED modulo [F13] I2, [G] 8.24A–B, [ADG] 11.2, [EHF] Thm 2.5 and 2B.1, and [O3] F2;
(b) has a GAP for first coordinates (referee B) and is superseded by 3E.8].** For a (U2)-arm x at a stage
ν ∈ B_m with top α:
- **(a) The copy zones of blocks m and m + 1 are shared, and an intrinsic reading makes them coherent.**
  - In block j ∈ {m, m + 1}, x and α are not <_{j−1}-comparable, since lev(x, α) = m + 1. So below
    min(h_x(j − 1), h_α(j − 1)) each of them copies from its own T_{j−1}-chain, and above the T_{j−1}-meet these are
    different vertices.
  - These coordinates are initial segments of the absolute positions ζ < ω_j. Every arm has them, so they are not
    private, and F4 does not reach them, since F4 acts only for j ≥ m + 2.
  - Pair each copy value of block m + 1 with z^{(m)}_{π_m(v)}(b(ζ)), where b is [F13] I2's transport. Pair each copy
    value of block m with z^{(m)}_{π_m(v)}(0, ζ). Then A_{xα} ∩ (P_m ∪ P_{m+1}) ⊆ b⁻¹[J_{βθ*}] ∪ slice⁻¹[J_{βθ*}].
    - The copy zone lies below h_α(m) = χ(m) < min(β, θ*), so its coordinates lie in D_β ∩ D_{θ*}, on the
      transport club.
    - Above both heights, the paired E-design of [G] 8.24A gives this; it is proved as 8.24B (i), (ii), not as
      [F13] I4, which is SKETCH (referee B).
    - This is [ADG] 11.2's tagging (block m + 1), done here for block m as well. Block j then carries the E-data
      of the two levels j − 1 and j, which is finite.
- **(b) Residual points of level ≤ m.** [GAP for first coordinates, referee B: the rows are fixed and must serve
  every star level m ≥ i at once. A level-i first coordinate would have to carry ⟨z^{(m)}_{π_m(v)}(κ(c)) : m ≥ i⟩,
  which is not a natural number. For copied vertices of block j, only m ≤ j − 2 is needed, which is finite, so that
  case stands. **Superseded by 3E.8**, which reads Φ^κ(v) itself at the absolute coordinate κ̂(c); this needs no
  level.]
  - Let c be an old first coordinate, or a copied vertex of a block j ≥ m + 2, with lev(c, x) = lev(c, α) = i ≤ m.
    Then c ∈ pred_i(x) ∩ pred_i(α), and its position ht_i(c) in both chains is the same.
  - Read c at κ(c) := the image of (ht_i(c), i) under a fixed injection ω_{m+1} × ω → ω_{m+1} × ω_m that keeps the
    first coordinate. κ is intrinsic, injective on each chain pred_i(α) (i ≤ m), and
    ht_i(c) < ht_i(α) = χ(i) ≤ χ(m) < min(β, θ*).
  - So residual agreement at level ≤ m lies in κ⁻¹[J_{βθ*}], with the same map for x and α, and κ is computed from
    ⟨C_γ : γ ≤ c⟩ ([EHF] 2B.1's scope).
- **(c) What is left.** Take ν ∈ C_m. After (IK), F4 with (Sp) (3E.2), the level tags (3E.4 (c)) and (a)–(b)
  (with (b) replaced by 3E.8's κ̂-tags for first coordinates), the part of the window of a (U2)-arm at which x and
  α are not read through a common map is contained in the set below. Blocks < m are handled by the fold of
  [G] 8.24F, not by (a)–(b) (referee B).

    Res^{m+1}_x(ν) := {c ∈ E(ν) : lev(c, x) = lev(c, α) = m + 1, ψ_x(c) ≠ ψ_α(c)}
      ∪ {ξ ∈ Ē(ν) ∩ pred_{j−1}(x) : j ≥ m + 2, lev(ξ, x) = lev(ξ, α) = m + 1, e_x(ξ) ≠ e_α(ξ)}.

  This is a part of the old layer, hence shared. Typical members are the fusion's own nodes w_μ (ω_m ≤ μ < ν),
  which satisfy ρ(w_μ, α) = μ. Such a node is coherent for x only if ρ(w_μ, x) = μ and the otp-components agree.

*Proof.*
- (a)
  - lev(x, α) = m + 1 means ω_m ≤ ρ(x, α) < ω_{m+1}. So x ∉ pred_m(α), and a fortiori x ∉ pred_{m−1}(α).
  - The three ranges of Lemma 8.1 per block are:
    - above both heights: the upper part;
    - between the heights: parity;
    - below both heights: the copy clause of each vertex, from its own chain.
  - The added component compares z_β and z_{θ*} at the same coordinate. This gives the inclusion, and (W) is kept
    as in 3E.4 (c) (i).
- (b)
  - lev(c, v) = i means ρ(c, v) < ω_i, that is, c ∈ pred_i(v). pred_i is a tree order, so the position of c is
    ht_i(c) = otp(pred_i(c)) in both chains.
  - For a block vertex, ξ = ξ^x_ζ = ξ^α_ζ at the same ζ, since x <_{j−1} α.
  - ht_i(α) = h_α(i) = χ(i) ([LABEL] 4.4, Heights, verbatim in W_η by [G] 8.15).
- (c)
  - The zones of [O3] F2 are Δ′_x = E(ν) ⊔ N_x and Inc_x ∪ {x} = Ē(ν) ⊔ N̄_x.
  - N_x and N̄_x are killed by F4 at stages in C_m. [w_ν, x] is killed by (IK).
  - What is left lies in E(ν) and Ē(ν). Coherent points are not in the zone; points of unequal level are cleaned
    by 3E.4 (c); points of equal level ≤ m are read intrinsically by (b). Blocks m and m + 1 are (a).
  - ρ(w_μ, α) = μ is the walk of [LABEL] 4.3 (b). ∎

**Lemma 3E.5′ (no uniform intrinsic reading at level m + 1) [PROVED modulo the proof of [G] Corollary 8.11, that
is Lemma 8.8 and F1_m].** In V[G_P], for any GCH ground V in which [F] 5.1–5.6 hold, let κ̇ be a name for a map
λ → ω_{m+1}. Then below every condition there is a <_{m+1}-chain of order type ω_m on which κ is constant.

*Proof.* Use the single-bit maps of [G] 8.11, and take (q*, y*) stable for all of them (Lemma 8.8).
- Attach v_0 above y*, and let r_0 ≤ q* decide κ(v_0) = k. After each step, attach (F3) a top y_ξ above the new
  node with ρ = 0, as in Lemma 8.8 (A). Write r′_ξ for the resulting condition.
- Successor step: (r′_ξ, y_ξ) ≤ (q*, y*), so stability at (r′_ξ, y_ξ) gives k ∈ U⁺(r′_ξ, y_ξ) (referee B). This gives
  r_{ξ+1} ≤ r′_ξ and v_{ξ+1} >_{m+1} y_ξ with κ(v_{ξ+1}) = k. The successor bound is
  ρ(y_ξ, y_{ξ+1}) ≤ max(ρ(y_ξ, v_{ξ+1}), 0) < ω_{m+1}.
- Limit step λ′ < ω_m: apply F1_m with the ladder of the attached tops {y_ξ : ξ < λ′}, not {v_ξ}. Every earlier
  limit ladder is the set of all earlier tops, as F1_m (ii) requires (as in 8.8 (B); referee B). This gives
  y_ξ <_{m+1} y_{λ′}. Continue from (r_{λ′}, y_{λ′}).
- After ω_m steps, take the F1_m lower bound once more (ω_m < ω_{m+1}). It forces that the nodes v_{ξ+1} form a
  <_{m+1}-chain of type ω_m with constant value k, since v_{ξ+1} <_{m+1} y_{ξ+1}. No thresholds are needed. The
  same proof runs with P^η × R^η over W_η, because Lemma 8.8 allows P × R. ∎

*Bearing [HEURISTIC].*
- An intrinsic reading of level-(m + 1) points into D (|D| = ℵ_{m+1}) therefore has ℵ_m-sized fibres on some
  <_{m+1}-chains. On such a fibre, one matrix coordinate carries ℵ_m reply values, ω1^{ℵ_m} = ℵ_{m+1} > θ = ℵ_m of
  them, which is more than (M)_θ's replies can hold.
- ht_{m+1} itself is injective on chains, but its values reach χ(m + 1) ≥ ω_{m+1}, outside every D_β.
- The lemma does not say that such a chain lies in a residual zone. So it rules out only a *uniform* reading, that
  is, a reading into D whose fibres are < ℵ_m on every <_{m+1}-chain (referee B).
  - Corollary 8.11 already excludes readings that are injective on chains.

**Proposition 3E.5″ (the residual vanishes one cone down) [PROVED from LIT-ρ (b), (c), (2.4) for ρ̄, [F] 4.1 (iii),
3C.2 (b), (c), Corollary 8.8′ and [LABEL] 4.2, 4.3].** Let ν be a limit stage in B_m, and let x > w_ν satisfy
w_ν <_m x, that is, r := ρ(w_ν, x) < ω_m.
- (a) Every c < w_ν with ψ_x(c) ≠ ψ_α(c) has ρ(c, α) ≤ r < ω_m. Every ξ < w_ν with ρ̄(ξ, x) ≠ ρ̄(ξ, α) has
  ρ(ξ, α) ≤ ρ̄(ξ, α) ≤ ρ̄(w_ν, x) < ω_m.
- (b) Hence Res^{m+1}_x(ν) = ∅, because Res^{m+1} ⊆ w_ν: E(ν) ⊆ w_ν by the proof of [O3] F2 (a), and
  Ē(ν) ⊆ E(ν) because ρ ≤ ρ̄ (referee C). This follows from (a) alone. For x = x_ν, the (U2)-arm at stage ν
  (ν ∈ C_m if F4 is used), it follows with (IK), the level tags, 3E.5 (a) and the κ̂-tags of 3E.8 that no part of
  x's window is read through different maps by x and α. Blocks < m go through the fold ([G] 8.24F). The second
  sentence inherits 3E.5's modulo list.
- (c) The top witnesses the corresponding cone at the stable node: ρ(y*_m, α) ≤ m < ω_m. Also ρ(y*_m, w_ν) ≤ m for
  every limit ν.

*Proof.*
- (a) For limit ν, w_ν ⊴ α (3C.2 (c)), so ρ(c, α) = ρ(c, w_ν) for c < w_ν (3C.2 (b)).
  - Suppose s := ρ(c, w_ν) > r. LIT-ρ (c) gives s ≤ max(ρ(c, x), r), so s ≤ ρ(c, x). LIT-ρ (b) gives
    ρ(c, x) ≤ max(s, r) = s. So ρ(c, x) = s = ρ(c, α).
  - For c′ < c, the same argument (with s > r) shows that ρ(c′, x) = s iff ρ(c′, w_ν) = s iff ρ(c′, α) = s. So the
    otp-components of ψ agree as well.
  - Hence ψ_x(c) ≠ ψ_α(c) forces ρ(c, α) ≤ r.
  - The ρ̄ statement is the same argument with the two inequalities (2.4) for ρ̄ ([O3] F2 (b)), using
    ρ̄(w_ν, x) < ω_m because r < ω_m ([F] 4.1 (iii)).
- (b) Every point of Res^{m+1} has level m + 1, that is, ρ(·, α) ≥ ω_m. By (a), no incoherent point below w_ν has
  this. Points in [w_ν, x) are killed by (IK). The rest is 3E.5 (a), (b) and 3E.4 (c).
- (c) Corollary 8.8′ makes every consecutive value ρ(y*_k, y*_{k+1}) equal to 0, so [LABEL] 4.2's formula gives
  ρ(y*_m, α_0) = m.
  - ρ(α_0, w_0) = 0.
  - ρ(w_0, w_ν) = 0 for limit ν, since w_0 = min C_{w_ν}. Likewise ρ(w_0, α) = 0.
  - Apply LIT-ρ (b). ∎

*What this reduces (Clean^{m+1}_m) to.*
- Suppose the star's capture clause could take its realizers in the **<_m-cone** of w_ν, instead of [G] §8.8's
  <_{m+1}-cone, at all but non-stationarily many ν ∈ T_a. Then Res^{m+1} = ∅ for every arm, and (Clean^{m+1}_m)
  holds.
- The arms would still have level m + 1, since ρ(x_ν, α) ≥ ν + 1 ≥ ω_m.
- For m ≥ 2, 3D.2 does not exclude this cone. **At m = 1 it does** (referee C): there r < ω_1, and c = w_μ with
  μ ∈ (max(r, ζ*), ω_1) gives, by (a), ρ(c, x) = ρ(c, α) < ω_1, against 3D.2 (d). Row takes m ≥ 2, as [G] 8.24
  does. For m ≥ 2, 3D.2 (e) excludes w_ν ⪯ x. With w_ν <_m x, the split points c ∈ pred_1(α) get
  ρ(c, x) ≤ max(ρ(c, α), r) = r, so 3D.2 (d)'s ρ(c, x) ≥ ω_1 only asks that r ≥ ω_1.
- [HEURISTIC] The natural Opponent answer is a level-m analogue ℓ_m of ℓ, built from comparisons along T_m-chains.
  - Such an arm inherits α's T_m-chain below w_ν, which contains the early nodes w_μ (μ < ω_m). That is where ℓ's
    mechanism works.
  - By analogy with ℓ's ℵ_2 values, ℓ_m records positions in T_m-chains and needs about ℵ_{m+1} values. That puts
    n_0(κ) above m, while Row takes the star level m ≥ max(1, n_0(κ)).
  - I have not checked whether a compressed ℓ_m exists. Nor does this section show that Res^{m+1} must be cleaned
    at all: unlike 3E.4 (a), no labelling is known that forces it, and the ω_1-valued replies cannot read ψ
    injectively at level m + 1.
- The stable triple must take t*_m's place in the staircase (ρ(y*_{m−1}, y) = 0), below the triple that is stable for
  V^m and U_m. Stability is then kept by heredity. Only limit stages are covered, since ρ(y*_m, w_ν) can be ≥ ω_m at
  successors. (Referee C.) The order refined by <_m is written ⊑_m below, to avoid a clash with GUESS's ≤_m.
- This is the stability of [G] 8.8 run one cone lower. Define V^{<m}_t(β) as V^m_t(β), with y <_m v in place of
  y <_{m+1} v. These sets are monotone for the order y ≤_m y′.
  - By (c), the top witnesses κ ∈ V^{<m}(θ*) at (r′, y*_m), and (p_ν, w_ν, ·) lies below t*_m in this order.
  - So [G] 8.8's large-min-C cofinality argument would go through verbatim, given a triple that is stable for all
    V^{<m}(β), β < ω_{m+1}.
- **Capacity [the ladder bound PROVED, from [G] Lemma 8.8 (C)'s computation; "the method's capacity" is a remark, as
  in [G] 8.8's remarks].**
  - A chain built with the ladder of all earlier tops has ρ(y_ξ, y_{λ′}) ≥ tp(C ∩ y_ξ) = ξ. So such chains stay in
    the <_m-order only for length ≤ ω_m.
  - Lemma 8.8's method therefore stabilises at most ℵ_m maps with values in P(ω_{m−1}) along <_m. Here ℵ_{m+1}
    maps (β < ω_{m+1}) are needed, with values in P(ω_m), or in P(ω_{m−1}) if the star level is chosen
    ≥ n_0 + 1.
  - Shrinking the free values to ℵ_m of them costs the chromatic choice, because ℵ_m free values lie in an initial
    segment of G^{(m)} (or H_m), which is countably chromatic (LIT-LHR; [ELC] 2.5 (b) for H_m). (Corrected reason,
    referee C.)
  - A reason that does not depend on the ladder: a lower bound z of ℵ_{m+1} nodes would need
    |pred_m(z)| > ℵ_m, but |pred_m(z)| ≤ ℵ_m by LIT-ρ (a) (referee C).
  - Shifting the star down one level shifts the residual down with it.
  - So the missing statement is **one cardinal beyond Lemma 8.8's capacity**, and I have no refuting labelling.

### 3E.6 [F13] I6 tested

- **(a) A second free value is not needed [PROVED, trivial].** The readings of 3E.5 use z^{(m)}_{π_m(v)} itself.
  A separate value β′ chosen by its own chromatic choice would need a choice in a tensor product of graphs.
  [F13]'s Hedetniemi caveat concerns G^{(m−1)} ⊗ G^{(m)} (corrected attribution, referee B). Here
  χ(H_m ⊗ H_m) = χ(H_m), and with β′ := β the point is moot. So nothing is lost.
- **(b) The private zone needs no new idea [PROVED: 3E.2].** N_x, N̄_x and [w_ν, x_ν] are killed by the top's late
  R-values, because they have a single owner. [F13] I4′'s "private" zone is therefore done, and (Clean_m) concerns
  the shared old layer only (3E.5 (c)).
- **(c) Shifted (Diff) on the shared zone [the count and the timing PROVED; the conclusion a remark].**
  - For a point of Res^{m+1}, x reads coordinate map_x(c) and α reads map_α(c). Cleaning by a shifted (Diff) needs
    the transition σ_{xα} = map_x ∘ map_α⁻¹ on Res^{m+1} to lie in the fixed family Σ of at most θ = ℵ_m injections.
    More precisely, the requirement is pointwise, map_x(c) ∈ Σ(map_α(c)), and then at most ℵ_m images stand against
    ℵ_{m+1} targets (referee B). The count below shows only that Σ cannot contain all transitions.
  - *Count.* Res^{m+1} has size ≤ ℵ_m and its coordinates lie in ω_{m+1} × ω_{m+1} (ψ-values of Δ′). So there are up
    to ℵ_{m+1}^{ℵ_m} = ℵ_{m+1} > |Σ| possible transitions.
  - *Timing.* The transitions are pair data of [EHF] 2B.1, decided by ⟨C_γ : γ ≤ α⟩, that is, by P^η and the
    fusion. A(θ) fixes Σ and (Diff) at level F_{ℵ_m}, before P^η (at the level of η⁺) and before R^η decides which
    vertices of λ carry the values β, θ*.
    - Each single σ_{xα} lies in W_η, since P^η × R^η adds no sequences of length ≤ η. What A(θ) cannot know is
      which σ goes with which activated edge.
  - So the shifted (Diff) helps only if the fusion captures arms whose transition lies in Σ. That is a cone
    property. The top witnesses it trivially (σ_{αα} = id ∈ Σ), so it is again a transfer of the kind left open in
    3E.9.
  - If the readings are intrinsic, then σ = id, and plain (Diff), that is [F13] I2's smallness of J_{βθ*},
    suffices. This is 3E.5.
  - 8.21E (capacity) bites top-side value avoidance (Lemma 3E.4′). It does not bite adjacency-based cleaning, which
    has no top-side choice.
- **Verdict on I6.** It works exactly where an intrinsic reading exists, and there no shift is needed. These places
  are blocks m and m + 1 (3E.5 (a)), and residual points of level ≤ m (3E.8's κ̂-tags, which replace 3E.5 (b)). On Res^{m+1} it needs a transfer that has not been
  shown. No uniform intrinsic reading exists there (3E.5′).

### 3E.7 (Former summary: withdrawn, replaced by 3E.9 after referees B and C)

### 3E.8 (Clean_m) for [G] Theorem 8.24H: κ̂-rows, and the critical residue

*Written after the coordinator's scope change of about 18:05: [G] Theorem 8.24H (GUESS §8.24, refereed) gives a Row
win with the (M)-π-rows modulo (Clean_m) and its listed inputs. It uses no ◇, no W′(ν) and no 3C.3 (b), so (R0) is
not needed unless (Clean_m) is proved through F4. Notation is as in [G] §8.24:*
- 8.24A is the rows;
- T^M is the targets;
- 8.24D is the addresses addr_v, the set Inc*, Coh¹ and Clean;
- 8.24F is fold_m and P_v.

*Idea.* Clean(x, α) forbids every agreement at incoherent coordinates. Row can instead change its fixed rows so
that most incoherent agreement is **forced to be agreement at a common, absolute coordinate**. The pattern argument
of 8.24G then reads it from the same slot. Three tags do this:
- the E-tag of [ADG] 11.2 on copy positions;
- the level tag of 3E.4 (c);
- a new tag: the vertex's own row read at the absolute coordinate κ̂(ξ) := (block lev(ξ, v) + 1, position
  ht_{lev(ξ,v)}(ξ)).

The tags depend on no level m, so one row family serves every m at once. The residue is the set of *critical*
points: points of level exactly m + 1 for both vertices whose reads differ.

**Definition 3E.8A (κ̂-rows).**
- For a node ξ < v let lev(ξ, v) be the least i < ω with ρ(ξ, v) < ω_i (ω_0 = ω; lev(v, v) = 0). Put
  κ̂_i(ξ) := the coordinate ht_i(ξ) of P_{i+1}. This is well defined because ht_i(ξ) = otp(pred_i(ξ)) < ω_{i+1}
  (LIT-ρ (a)). κ̂ reads only ⟨C_γ : γ ≤ ξ⟩. (For i = 0, <_0, pred_0 and ht_0 are not defined in [F]. [F] 4.1 (i),
  (ii) hold at i = 0 with the same proof. The code ⟨·, ·, ·, ·⟩ below is injective on ω⁴. Referee D.)
- Start from the (M)-π-rows Φ of 8.24A and define Φ^κ by recursion on the block.
  - The upper parts and the parity range are unchanged.
  - For j ≥ 2, ζ ≤ h_v(j−1), ξ = ξ^v_ζ and i = lev(ξ, v) ≤ j − 1:

      R^κ_j(v)(ζ) = 2·⟨R^κ_{j−1}(v)(κ^j_v(ζ)), E^{j−1}_v(ζ), i, T^j_v(ζ)⟩ + 1.

    Here T^j_v(ζ) = Φ^κ(v)(κ̂_i(ξ)) if i ≤ j − 2, and T^j_v(ζ) = 0 if i = j − 1. E^{j−1}_v is 8.24A's E-datum
    ⟨F^{j−1}_v, σ^j_v⟩, read on all of ω_j as in [ADG] 11.2.
  - κ̂_i(ξ) lies in block i + 1 ≤ j − 1, so the recursion is well founded.
- The realisation rows are z^κ_a(c, ξ) = ⟨F^κ_a(c), Φ^κ(a)(ξ)⟩, where i = lev(c, a) and

    F^κ_a(c) = ⟨Φ(a)(ψ_a c), Φ^κ(a)(ψ_a c), i, Φ^κ(a)(κ̂_i(c))⟩.

  The untagged component Φ(a)(ψ_a c) keeps the pinning fold unchanged.
- Write A^κ = agree(Φ^κ x, Φ^κ α) and J^κ for the windows.

**Lemma 3E.8B (nothing is lost) [PROVED from [G] Lemma 8.1, 8.24B and [ADG] 11.2].** For every pair and every m:
- (i) J^κ_{xα} ⊆ J_{xα} and A^κ ⊆ A. Hence the following hold verbatim for Φ^κ:
  - Lemma 8.1 (a) and 8.24B (iii);
  - Lemma 8.9 (a): no move is faulty, and a commitment containing J contains J^κ;
  - 8.24C, the pinning fold, and the target set T^M, since E, π and H are unchanged.
- (ii) Let (x, α) ∈ T^M have level m + 1, and let β′ < θ′ be π_m(x) and π_m(α) in increasing order.
  - Every ζ ∈ A^κ ∩ P_{m+1} satisfies ζ < β′ and b_m(ζ) ∈ J_{β′θ′}. This includes the points below the heights.
  - Every ζ ∈ A^κ ∩ P_m satisfies (0, ζ) ∈ J_{β′θ′}, again including the points below the heights.

*Proof.*
- (i) Define decoders p_j by p_j(2n) = 2n and p_j(2·⟨a, e, i, t⟩ + 1) = 2·p_{j−1}(a) + 1. By induction on j,
  R_j(v)(ζ) = p_j(R^κ_j(v)(ζ)). So agreement of Φ^κ at a coordinate implies agreement of Φ there.
  - The first component F^κ contains Φ(a)(ψ_a c), so agreement of F^κ implies agreement of the old first
    component.
  - The listed statements are upper bounds on A or J, or statements about labels, heights, π and the
    upper-part set S_{xα}. S_{xα} is unchanged. This is [ADG] 11.2 (b)'s argument.
- (ii) Equal values on a position of P_{m+1} are both even, both odd, or mixed.
  - Mixed: one value is a copy and the other is in the upper part, and parity separates them.
  - Both odd, that is, both copies: the E^m-tags agree, so F^m_x(ζ) = F^m_α(ζ). Both even, that is, both in the
    upper part: the E^m-components agree, so F^m_x(ζ) = F^m_α(ζ) as well.
  - In either case, 8.24B (i)'s parity argument on F^m gives ζ < β′ and b_m(ζ) ∈ J. (If b_m(ζ) ∈ D_β for β ∈ C_m,
    then ζ < β. A mixed even/odd pair is impossible. Two odd values c^m_ζ(β) = c^m_ζ(θ) contradict the properness
    of c^m_ζ on the edge.)
  - On P_m the σ^m-component of the tag E^{m−1} gives (0, ζ) ∈ J_{β′θ′}, because β′ ≥ 1. This is 8.24B (ii),
    below the heights included. ∎

**Definition 3E.8C (modified addresses; critical points).** Fix m ≥ 2 and a vertex v.
- *Chains.* Take ζ in a block j ≥ m + 2 with ζ ≤ h_v(j−1). Let ξ = ξ^v_ζ, the node *read* at ζ, and let
  i = lev(ξ, v).
  - If i ≤ m, *jump* to κ̂_i(ξ) ∈ P_{≤m+1} and stop.
  - If i ≥ m + 1, take the standard step to κ^j_v(ζ) = ρ̄(ξ, v) ∈ P_{j−1}.

  Continue while the position is in a block ≥ m + 2 and at or below v's height there. Stop in P_{≤m+1}, or above
  the height.
- *Addresses.* addr*_v(ζ) = (the endpoint, the finite record of blocks and step types). For ζ ∈ P_{≤m+1},
  addr*_v(ζ) = (ζ, ∅).
- *First coordinates.* Let i = lev(c, v).
  - If i ≤ m: addr*_v(c) = (i, κ̂, addr*_v(κ̂_i(c))).
  - If i ≥ m + 1: addr*_v(c) = (i, ψ, addr*_v(ψ_v(c))).
- *Injectivity.* Given v, addr* determines the point.
  - A jump is inverted by recovering the node from (i, ht_i), as the element of pred_i(v) of that height, and then
    ζ = ht_{j−1}(node).
  - Standard steps are injective ([COF] 5.1 (iii)). ψ_v is injective.
- *Critical points.* Let (x, α) have level m + 1.
  - A node ξ is *critical* if lev(ξ, x) = lev(ξ, α) = m + 1 and ρ̄(ξ, x) ≠ ρ̄(ξ, α).
  - A first coordinate c is *critical* if lev(c, x) = lev(c, α) = m + 1 and ψ_x(c) ≠ ψ_α(c).
- **Clean^κ(x, α)** holds iff both of the following hold:
  - no c ∈ J¹(J^κ_{xα}) is critical;
  - no x-chain of a point of A^κ_{xα} in the blocks ≥ m + 2, and none of ψ_x(c) for c ∈ J¹ of level ≥ m + 1,
    reads a critical node by a standard step.
- **(Clean^κ_m)** is 8.24's (Clean_m) with Clean^κ in place of Clean: the fusion of 8.24C, run with the pattern tasks
  of 8.24H (2), can be arranged so that every top α and every live level-m task a = (m, k, β, p) with
  β ∈ N_{H_m}(π_m(α)) ∩ D_m have an arm x with Clean^κ(x, α).

**Lemma 3E.8D (coherence up to critical points) [PROVED from LIT-ρ (2.5) for ρ̄, [F] 4.1 (iii), Lemma 8.1 (a) and
3E.8B].** Let (x, α) ∈ T^M have level m + 1, m ≥ 2, and assume Clean^κ(x, α).
- (a) Let ζ ∈ A^κ lie in a block j ≥ m + 2. Then ζ lies below both (j−1)-heights, the node read at ζ is the same
  for x and α, and it has the same level for both.
- (b) A node or first coordinate with level ≥ m + 2 for x or for α is coherent: ρ̄(ξ, x) = ρ̄(ξ, α), respectively
  ψ_x(c) = ψ_α(c).
- (c) For every (c, ξ) ∈ J^κ_{xα}:
  - addr*_x(c) = addr*_α(c) and addr*_x(ξ) = addr*_α(ξ), and the two addresses determine the same point for x
    and for α;
  - every endpoint lies in A^κ ∩ P_{≤m+1}.

*Proof.*
- (a)
  - Above both heights, d^j separates the H_{j−1}-edge (Lemma 8.1 (a), as in 8.24E). Between the heights, parity
    separates.
  - Below both heights: j − 1 ≥ m + 1, so x <_{j−1} α and pred_{j−1}(x) = pred_{j−1}(α) ∩ x. So the ζ-th node is the
    same. Equal copy values give equal level tags.
- (b) Suppose ρ̄(ξ, x) ≠ ρ̄(ξ, α).
  - (2.5) gives ρ̄(ξ, x) ≤ ρ̄(x, α) < ω_{m+1}, so lev(ξ, x) ≤ m + 1, because ρ ≤ ρ̄.
  - Also ρ̄(ξ, α) ≤ max(ρ̄(ξ, x), ρ̄(x, α)) < ω_{m+1}, so lev(ξ, α) ≤ m + 1.
  - For first coordinates: if lev(c, x) ≥ m + 2, then ρ(c, x) ≥ ω_{m+1} > ρ(x, α), so c ∉ Δ′. Then c ∈ Coh¹
    ([E] Lemma 8.2, as cited in 8.24D). The α-side is the same, using LIT-ρ (b).
- (c) Induction along the x-chain. Let ζ_k ∈ A^κ be in a block ≥ m + 2, and let ξ be the common node of (a), with
  level i.
  - If i ≤ m, the T-tags agree. So Φ^κ x and Φ^κ α agree at κ̂_i(ξ), and the endpoint κ̂_i(ξ) ∈ A^κ ∩ P_{≤m+1} is
    the same coordinate for both, because κ̂ is intrinsic.
  - If i ≥ m + 1, the reads agree: by Clean^κ if i = m + 1, and by (b) if i ≥ m + 2. So the next position is the
    same, and equal copy values give equal first components, so it lies in A^κ.
  - The chain cannot stop above a height in a block ≥ m + 2, by (a). So it ends in A^κ ∩ P_{≤m+1}.
  - First coordinates c ∈ J¹:
    - Equal F^κ give equal levels i, with Φ^κ-agreement at κ̂_i(c) and at ψ(c).
    - If i ≤ m, κ̂_i(c) ∈ P_{≤m+1} is a common endpoint.
    - If i ≥ m + 1, c is coherent: by Clean^κ if i = m + 1, and by (b) if i ≥ m + 2. So ψ_x(c) = ψ_α(c) ∈ A^κ, and
      the chain argument applies to it.
  - The same point: inverting the common record gives the same node at each step, by (a) and the intrinsic κ̂.
    c is recovered from (i, ht_i(c)) inside pred_i(x) ∩ pred_i(α), or from the common ψ-value. ∎

**Theorem 3E.8E ((Clean_m) may be weakened to (Clean^κ_m)) [PROVED modulo the inputs of [G] Theorem 8.24H / 8.24H* as
listed there, 8.24F–G as written, and the definability of lev and κ̂ within [EHF] 2B.1's scope (3E.4 (c) (iv));
referee D].** Replace in [G] §8.24:
- the rows by Φ^κ;
- addr by addr*;
- 8.24F's types as follows: an endpoint in Z(v) is Z-type; an endpoint q in P_m above h_v(m−1) is E-type with
  pull-back (0, q); an endpoint q ∈ P_{m+1} (below or above h_v(m)) is E-type with pull-back b_m(q) if
  b_m(q) ∈ D_{π_m(v)}, and dead otherwise;
- Clean by Clean^κ;
- every other endpoint, that is, one above a height in a block ≥ m + 2, is dead (referee D).

Then Lemma 8.24G, Theorem 8.24H and Theorem 8.24H* hold. In particular, suppose I_c ⊆ ω ∖ {0, 1} is infinite and
(Clean^κ_m) holds for all m ∈ I_c **jointly in one fusion**, as in [G] 8.25.3's (Clean^{joint}) (Referee 11's fix to
8.24H; referee D). Then Row wins 𝔊^{T,W}_η with these fixed moves in V*, and the rest of 8.24H*'s conclusion
follows.

*Proof.*
- *Counts.*
  - The Z-type addresses of v have ≤ ℵ_{m−1} endpoints, each with countably many records. First coordinates add a
    finite level and a tag. So fold_m(v) still has ≤ ω_m · ω1^{ℵ_{m−1}} = ℵ_m values.
  - Each pull-back t ∈ D_β has at most two endpoints, (0, q) and b_m(q′), each with countably many records. So
    P_v(t) and P_v(s, t) have the slot counts of 8.24F.
  - fold_m and P_v are names determined by v and u̇ alone, by (M4): κ̂, lev and the tags read ⟨C_γ : γ ≤ v⟩ and π(v).
- *8.24G.* Let (c, ξ) ∈ J^κ_{xα}.
  - By 3E.8D (c), both coordinates have the same addresses for x and α, the addresses hold the same point, and the
    endpoints lie in A^κ ∩ P_{≤m+1}.
  - An endpoint in P_{m+1} has pull-back in J_{β′θ′} by 3E.8B (ii), so it is never dead. An endpoint in P_m above
    both (m−1)-heights has pull-back (0, q) ∈ J. Above exactly one height, parity separates. Equal folds give
    Z(x) = Z(α).
  - The case analysis (Z, Z), (Z, E), (E, Z), (E, E) of 8.24G then reads equal values.
- *8.24H, 8.24H*.* Their proofs use Clean at step (4), to pick the arm (trivially), and through 8.24G at step (5).
  They use the rows only through 8.24B (iii), 8.24C and (M4). These hold for Φ^κ by 3E.8B (i) and the count above.
  ∎

**Corollary 3E.8F (what Clean^κ no longer asks) [PROVED from 3E.8D].** Clean ⟹ Clean^κ.
- A coherent 8.24-chain reads equal nodes with equal reads at every step. The modified chain agrees with it up to
  its first jump.
- Clean^κ tolerates agreement at every point whose modified x-chain reads no critical node by a standard step.
  Such chains may pass through coherent nodes of level ≥ m + 1 and may jump at nodes of level ≤ m (referee D). It
  also tolerates every point that reads nodes of unequal levels, since those are not in A^κ. The converse of
  Clean ⟹ Clean^κ is not shown here. An example would need an Inc*-point in A^κ whose chain reads no critical node.
  Four kinds of points that Clean constrains and Clean^κ does not:
  - the height points s_x of blocks ≥ m + 2: they read x, with lev(x, x) = 0 ≠ m + 1 = lev(x, α), so the level tag
    removes them from A^κ;
  - all Inc*-points of block m + 1 (3E.8B (ii));
  - all incoherent points reading a node of level ≤ m (jumps);
  - all incoherent first coordinates of level ≤ m.

  In particular, 3D.2's forced ℵ_1-incoherence and [ADG] 11.3's fold points are removed:
  - 3D.2's split points have unequal levels;
  - [ADG] 11.3's fold points are removed: position 0 reads node 0, and ρ(0, ·) = 0 gives level 0. So the chain
    jumps to P_1, which is Z-type.
  - But folds at other fixed positions, in the style of [ADG] 11.5, can force agreement at level-(m+1) nodes. By
    [ADG] 11.4 these are critical for all but ≤ ℵ_m arms (referee D).
- **What is left** is the *critical residue*: level-(m + 1) nodes with ρ̄(ξ, x) ≠ ρ̄(ξ, α), and level-(m + 1) first
  coordinates with ψ_x(c) ≠ ψ_α(c).
  - At a critical node read from block m + 2, agreement is a cross-read of two block-(m + 1) values at the two
    coordinates y_x = ρ̄(ξ, x) ≠ y_α = ρ̄(ξ, α). By 3E.8B (ii) and the tag, it is a cross-read of the matrix rows,
    z_β(b_m(y_x)) = z_θ(b_m(y_α)) (even case), or an odd-case coincidence of the ground colourings.
  - Read from a block j ≥ m + 3, the step lands in P_{j−1}. The cross-read is then one of block-(j−1) values with
    E^{j−2}-tags, and 3E.8B (ii) does not apply (referee D).
  - This is exactly [F13] I6's and [ADG] 11.6's shifted-(Diff) question, now confined to level m + 1.

**Proposition 3E.8G (the critical residue in the two cones) [PROVED from 3E.5″ (a), with referee C's fixes].** Let x
be an arm attached at a limit stage ν, with x > w_ν and w_ν ⊴ α.
- (a) If w_ν <_m x, then no node or first coordinate below w_ν is critical. So every critical point of (x, α) lies
  in [w_ν, x). These points are private to the arm at stage ν: the intervals [w_ν, x_ν] of different stages are
  disjoint.
- (b) For a (U2)-arm of [G] §8.8's <_{m+1}-cone, the critical points below w_ν lie in the union of two sets:
  - {ξ < w_ν : ω_m ≤ ρ̄(ξ, w_ν) ≤ ρ̄(w_ν, x)}, for nodes;
  - {c < w_ν : ω_m ≤ ρ(c, w_ν) ≤ ρ(w_ν, x)}, for first coordinates (referee D).

  The union has size ≤ ℵ_m and is fixed by w_ν and (ρ, ρ̄)(w_ν, x). Each stage has one arm. The sharing is with arms
  at later limit stages μ: w_ν ⊴ w_μ gives the same walk data below w_ν.

*Proof.*
- (a) Use 3E.5″ (a) with ρ̄ for nodes: an incoherent node below w_ν has ρ̄(·, α) ≤ ρ̄(w_ν, x) < ω_m. For first
  coordinates use its ρ-form (referee D): ρ(c, α) ≤ ρ(w_ν, x) < ω_m. Either way the point has level ≤ m for α, so
  it is not critical. Disjointness holds because
  x_ν < w_{ν+1}.
- (b) The same argument with ρ̄(w_ν, x) < ω_{m+1}. An incoherent point has ρ̄(ξ, α) = ρ̄(ξ, w_ν) ≤ ρ̄(w_ν, x)
  (3C.2 (b) for ρ̄), and it is critical only if that value is ≥ ω_m. ∎

*Consequences for (Clean^κ_m) [the implication "(Cap_{<m}) + private kill ⟹ (Clean^κ_m)" PROVED by (a); the private
kill SKETCH here and PROVED in 3E.11; (Cap_{<m}) OPEN; referee D].*
- *Private part.* The critical points in [w_ν, x) can be killed from the top's side if the rows carry [O3] F4's
  anti-tags τ′ on first components and τ in the copy clause, with the top choosing τ′_α, τ_α last (rule (IK) of
  3C.3).
  - Each point of [w_ν, x_ν] belongs to one arm at most, so at most two values are to be avoided (3E.2 (e)'s count;
    no (Sp) is needed for intervals).
  - This uses τ-data on the top, decided by the fusion's final condition. In [G] 8.24H, the top α is the fusion's
    own top node, so this is available.
  - Adding τ-components shrinks windows, so 3E.8B (i) still applies.
  - [SKETCH: 8.24F's fold must then include no τ-value. It does not need to, because killed points are not in
    A^κ.]
- *Shared part.*
  - **(Cap_{<m})**: in the fusion of 8.24C with the pattern tasks of 8.24H (2), for every m ∈ I_c, every top and
    every live task (m, κ, β, p, ι) should have a realiser in the <_m-cone of a limit stage node w_ν.
  - Given (Cap_{<m}) and the private kill, (Clean^κ_m) holds by (a).
  - Because 8.24H has the pattern p in the task, referee C's caveat is met inside 8.24's framework: the pattern part
    of LIVE^ex is the task's p.
  - Capture in the <_m-cone needs a triple that is stable for ℵ_{m+1} monotone maps V^{<m}(β, p), in the order
    refined by <_m. No node z has ℵ_{m+1} nodes below it in <_m (|pred_m(z)| ≤ ℵ_m, LIT-ρ (a)). So Lemma 8.8's
    chain method cannot produce such a triple [a remark, as in 3E.5″; the bound |pred_m(z)| ≤ ℵ_m itself is PROVED;
    no refutation of (Cap_{<m}) itself].
- *Without the finer cone.* The shared critical residue is the set of (b). It has size ≤ ℵ_m and is shared by all
  arms at stage ν with the same value ρ̄(w_ν, x). Top-side avoidance there needs the cone property of Lemma 3E.4′.
  Row-side avoidance needs the cross-read question of 3E.8F.

**3E.8H ((Clean^{joint}) of [G] 8.25.3 in κ̂-form) [the reduction PROVED by 3E.8E; the statement OPEN].** [G] §8.25
(read at about 18:10) proves the two technical inputs of 8.24H, as Lemma 8.25A and Proposition 8.25B, and it
isolates (Clean^{joint}) as the one remaining hypothesis. Theorem 3E.8E gives the following weakening of it.
- Use the κ̂-rows Φ^κ in place of Φ. With this change, Lemma 8.25A and Proposition 8.25B hold verbatim:
  - they use the rows only through 8.24B (iii) and through the names Ṗ_v;
  - the names Ṗ_v are still canonical (M4), since lev, κ̂ and the tags read only ⟨C_γ : γ ≤ v⟩ and π(v);
  - windows only shrink (3E.8B (i)).
- **(Clean^{κ,joint})** is (Clean^{joint}) with its clauses (C1), (C2) weakened as follows.
  - (C1^κ): for every ζ ∈ A^κ_{xα} in a block ≥ m + 2, the x-chain of ζ (3E.8C) reads no critical node by a
    standard step.
  - (C2^κ): no c ∈ J¹(J^κ_{xα}) is a critical first coordinate, and for c ∈ J¹ of level ≥ m + 1, the x-chain of
    ψ_x(c) reads no critical node.
  - Critical points are points of level exactly m + 1 for both x and α, with ρ̄(ξ, x) ≠ ρ̄(ξ, α) for nodes and
    ψ_x(c) ≠ ψ_α(c) for first coordinates.
- *Reduction.* (Clean^{κ,joint}) ⟹ Row wins 𝔊^{T,W}_η with the fixed κ̂-rows in V* and in W_η⁺, modulo the inputs of
  [G] 8.24H*. The proof is 8.25.3's reduction, with 3E.8E in place of 8.24G.
- *What is known.*
  - 8.25.3's first bullet ("Inc* is non-empty, by 3D.2′ (c)") no longer bites. The ℵ_1 forced points have unequal
    levels, so they are not in A^κ (3E.4 (c), 3E.8F).
  - For an arm x_ν in 8.25B's <_{m+1}-cone, the critical points below w_ν lie in the shared set
    S_ν(ρ̄(w_ν, x_ν)) of 3E.8G (b). Those in [w_ν, x_ν) are private.
  - For an arm in the <_m-cone of w_ν, S_ν is empty (3E.8G (a)).
- *Remark on the count [HEURISTIC].* In 8.25B's version (E), θ*_m is fixed at the set-up, and only β < θ*_m occur.
  - The match needs p′ = p* only on Ω(J_{βθ*}), with |J_{βθ*}| < ℵ_m, so only ℵ_m^{<ℵ_m} = ℵ_m restricted patterns
    per β matter.
  - So, once θ*_m is fixed, capture in the <_m-cone would need stability for only ℵ_m monotone maps. With labels
    < ω_{m−1}, which Row gets by taking n(κ) ≥ n_0(κ) + 1, this is within the chain method's capacity along <_m.
  - The circularity is in θ*_m. The choice must be made from the <_m-values 𝒜^{<m}(β) for all β ∈ C_m, and those
    are not stable. Refining the triple shrinks them and may destroy the choice property.
  - I found no fixed point of this loop. That is the sharpest form of (Cap_{<m}) I can state.

**3E.8I (two attempts on the critical residue, and why they fail) [the counts PROVED; the conclusions remarks].**
- *(a) Avoidance by spreading.*
  - Add to the copy clause, at nodes of level m + 1, the tag z^{(m)}_{π_m(v)}(g(ξ)), with g: λ → D an intrinsic ground
    map. Then a critical node can be read by an agreement point only if g(ξ) ∈ J_{βθ*}. This is [F14] J6's residue.
  - With ℵ_{m+1} arms per task (8.25B), some arm x would avoid J if every d ∈ D lay in g[crit(x, α)] for at most ℵ_m
    arms x.
  - But by [ADG] 11.4 a level-(m + 1) node of α's chain below w_ν is coherent for at most ℵ_m arms above it. So every
    such node is critical for all but ℵ_m of the arms for which it has level m + 1. Spreading fails at every d in the
    image of such nodes.
- *(b) Reads in the pattern.* Let the pattern of v record v's reads on g-fibres. Then the choice lemma (p′ = p* on
  J) would force equal reads at every node with g(ξ) ∈ J, and the tag in (a) would kill the rest.
  - But a read ρ̄(ξ, v) of a level-(m + 1) node lies in [ω_m, ω_{m+1}), so it has ℵ_{m+1} possible values.
  - Pattern values must be < θ = ℵ_m ([G] 8.24F, (M)_θ). Even one read per coordinate does not fit.
  - Coding reads relative to the stage node w_ν is a node-dependent clause, which [F14] J7 and [OPP5] Z2 say has no
    stability.
- So the critical residue is exactly where Row's information (ℵ_{m+1} possible reads) exceeds the capacity of the
  choice lemma (θ = ℵ_m). This is one more instance of [G] 8.21E's capacity bound, in the (M)-π-row setting.

### 3E.10 FABLE14's tests (J5) and (J7)

*Coordinator request of about 18:05: [F14] = p1175ideas/IDEAS-FABLE14.md (unrefereed), J5 and J7, on [G] 8.25.3's
(Clean^{joint}). Referee E's fixes are applied.*

**Proposition 3E.10A (J5: the constant region, sharpened) [PROVED from [F] Theorem 4.2's row definition, [G] Lemma 8.1,
8.24A and [OPP4] G2].** Use the 8.24A rows as written: E-data only on the upper parts, untagged copy clause, and
R_0 = R_1 = 0.
- *Full chains.* For a vertex v and a coordinate ζ of block j, apply the copy step ζ ↦ κ^j_v(ζ) = e^{j−1}_v(ξ^v_ζ)
  while the position is a copy position, that is, at or below v's height in its block. At the height point the
  target is e(v) = 0. Each step lowers the block by exactly one. Block 1 has no copy clause, so chains reach at
  most P_1.
- (a) If v's full chain of ζ reaches the copy zone of block 2, then Φ(v)(ζ) = f^{j−2}(1), where f(n) = 2n + 1.
  Lemma 8.1 puts E^1 only on h_v(1) < ζ, so every copy value of block 2 is 2·R_1(·) + 1 = 1.
  - So, for every pair x < α and every ζ whose x-chain and α-chain both reach block 2's copy zone, ζ ∈ A_{xα},
    whatever the two paths are. FABLE14's "after the same number of steps" is automatic: both chains start at the
    same ζ, and each drops one block per step.
  - In particular (C1) fails at every such ζ ∈ Inc* whenever J¹_{xα} ≠ ∅. (C1) is conditional on that in 8.25.3,
    and [G] 8.25D has the same omission.
- (b) (C2) fails at every c < x with ψ_x(c) ≠ ψ_α(c) whose two ψ-images lie in the same block and both are such
  points, or both lie in P_0 ∪ P_1. The values f^{j−2}(1) differ for different j.
  - Where ψ-values go is a coding convention. p1175e 8.2 says only "coded into η", and [F] 4.2's partition of ℵ_ω
    into blocks is arbitrary. [EHF] 2B.1's "block coding" concerns fold values, not where ψ lands.
  - Under the natural convention (P_0 ∪ P_1 identified with ω_1, with Gödel pairing), every c with ρ(c, x),
    ρ(c, α) < ω_1 has both ψ-values in P_0 ∪ P_1.
- (c) *Where such c sit for matching arms* [PROVED from 3D.2 (d) and p1175e 8.2's argument]. Let x be a same-ℓ
  H-neighbour of α at a stage of B_m, with lev(x, α) = m + 1, as 3D.2 (d) with j = m requires. Let
  y_m = p_{ξ_m(α)}(α) ∈ pred_1(α) be 3D.2 (a)'s node.
  - y_m < w_{ω_1} < x. So 3D.2 (d), y_m ∉ pred_1(x), says ρ(y_m, x) ≥ ω_1. It also gives
    pred_1(x) ∩ pred_1(α) ⊆ y_m, hence ⊆ pred_1(y_m).
  - The set {c < y_m : ρ(c, y_m) ≤ ρ(y_m, α)} is countable by LIT-ρ (a), since ρ(y_m, α) < ω_1. Off it,
    ψ_α = ψ_{y_m}, by 8.2's fibre argument.
  - The same route would give ψ_x(c) = ψ_{y_m}(c) only when ρ(c, y_m) > ρ(y_m, x) ≥ ω_1. That fails on
    pred_1(y_m).
  - Every c ∈ pred_1(x) lies in Δ′, since ρ(x, α) ≥ ω_m. On the common T_1-predecessors, 8.2's route and LIT-ρ
    (b), (c) give nothing towards ψ_x = ψ_α.
- (d) *Occurrence [OPEN].* I could not decide in the hour whether a matching arm has such a c with
  ψ_x(c) ≠ ψ_α(c), or such a ζ ∈ Inc* with both full chains reaching block 2's copy zone. The answer depends on
  how the arm's walks enter the staircase below y_m, and on the heights of x and α in the low blocks.
  - So (Clean^{joint}) for the rows as written carries the unchecked extra demand (Low) of [F14] J5, in the
    sharpened form of (a), (b).

**Corollary 3E.10B (J5's points are harmless for the κ̂-rows) [PROVED from 3E.8B–D, under the natural ψ-convention of
(b); referee E's corrections applied].** For Φ^κ with Clean^κ, the points of 3E.10A never make Clean^κ fail. The
κ̂-rows do not repair (C1) or (C2) at these points. At a level-0 point, F^κ = ⟨0, 0, 0, 0⟩ for both vertices. The
points are harmless because Clean^κ asks nothing of them.
- *First coordinates, the P_0 ∪ P_1 half of (b).* Under the natural convention, both levels are ≤ 1.
  - If the levels differ, the level tag separates.
  - If they are equal, the point has a κ̂-address (3E.8C), and Clean^κ asks nothing of it.
  - Under another coding, a critical c with both ψ-images in P_0 ∪ P_1 would reduce to agreement at κ̂_{m+1}(c). The
    argument here does not cover that case.
- *First coordinates, the block half of (b).* The level equals the block j for both vertices.
  - j ≤ m is harmless, as above.
  - j ≥ m + 2 is impossible by 3E.8D (b).
  - j = m + 1 makes c critical. There F^κ compares Φ^κ at two different ψ-images, which carry E^m-tags, so the
    constant region does not force agreement.
- *Block points.* For ζ ∈ A^κ, the two modified chains coincide up to the first critical standard step (3E.8D (a)
  and its induction), and Clean^κ forbids that step.
  - Jumps at level-0 nodes do land in P_1, and after a critical standard step the chains can jump to different
    points. But such a chain already violates Clean^κ, or, in 3E.11, is killed.
- *Values at the critical reads are not constant.* They lie in blocks ≥ m + 1 and carry F^{j−2}-tags with
  j − 2 ≥ m ≥ 2 (3E.8B (ii)).
  - σ^j_v alone is not enough: it is ≡ 0 when π_j(v) = 0.
- [F14]'s own fix, a datum in the first component only, repairs (C2) only where the tag differs. J6's tag is ⟨0⟩ at
  level 0, so it separates nothing there. It does not touch (C1).

**Proposition 3E.10C (J7: the W_η scope of 3D.2 is closed) [PROVED modulo [TOWER] 4.3 with its proof, [FR] §§5.3–5.4,
[COF] 6.5, 10.3 and 10.6, as written; referee E's corrections applied].**
- 3D.2 and 3D.2′ hold for the fusions of [G] 8.15 in W_η[P^η × R^η]. This is 3E.3 (c): referee A checked the B_0
  internals item by item against TOWER 4.3's proof.
  - Stage 0's t_0 is ground, and min C_{χ(i)} = t_0(i).
  - (I3) holds.
  - The B_pre bookkeeping holds.
  - Steps 2, 4, 5 at B_pre stages, with the ground default t^d.
  - The ladder rule holds.
  - M′^{(1)} ∩ V = M^{(1)}.
  - p_{ν_0} ∈ M′^{(1)}.
- They also hold for [FR] §5's fusion, which is the fusion of [G] 8.25B. That fusion is [COF] 10.6 over W_η with
  SCP_δ, base j_0 = 1, in the form of TOWER 4.3 ([FR] (G2)), and with the invariant p_ν ∈ M′^{(bl(ν)+1)}
  ([FR] 5.4). The fusion-side facts that 3D.2's proof uses are:
  - (i) The B_pre bookkeeping over M′^{(1)} ∩ X. It makes t_0, and the t_ζ of 3D.2 (c), function tasks of B_pre
    stages, and Raise ([COF] 10.3) gives h > f on J there. [FR] 5.4: "function tasks: raise"; "B_pre: raise or
    attach".
  - (ii) There are no captures and no R-changes at B_pre. The colour tasks (0, n, k) have n ∈ J and run at stages
    of B_n. So p_{ν_0} ∈ M′^{(1)} for ν_0 < ω_1. Function tasks do act at B_pre, and 3D.2 needs them.
  - (iii) The diagonal-ladder facts [LABEL] 4.3 (a)–(c) and 3C.2 (c). In [FR] these are [COF] 6.5 (b), (c) with
    bl + 1 = 1 on B_pre.
  - (iv) For 8.25B's arms, w_ν <_{m+1} x_ν and lev(x_ν, α) = m + 1 ([FR] 5.4, 5.5).
  - h_α(i) = χ(i) is a fusion fact ([COF] 6.5 (c) with the function tasks). Only min C_{χ(i)} = t_0(i) and
    t_ζ(i) ∈ C_{χ(i)} come from SCP.
  - Adding pattern tasks ([G] 8.25B) changes only the tasks at the stages B_m, m ≥ 2.
- *Consequences.*
  - [G] 8.25.3's citation of 3D.2′ (c) for "Inc* ≠ ∅" is justified in 𝔻4, for type names that fold ℓ, as
    3D.2′ (c) presupposes. The step from ρ-incoherent w_μ to Inc* holds because ρ̄ encodes ρ. So [G] 8.25.4's
    correction ("L[K]-only") can be withdrawn.
  - [F14] J7's cheapest route fails in 𝔻4 as in L[K]. Against the labelling ℓ, no same-label arm with w_ν ⪯ x is
    H-adjacent to the top (3D.2 (e)). So ⊴-arms, whose old layer would be coherent ([OPP4] G1), are not live.
  - With the κ̂-rows, the forced early-split points have unequal levels. So they are harmless (3E.8F).
  - A soft consistency remark: [F14] J7 (Small zone) agrees with 3E.8G. A zone below level m + 1 needs the <_m- or
    <_{m−1}-cone, which meets the capacity bound |pred_m(z)| ≤ ℵ_m.

### 3E.11 The private kill in 𝔻4: (IK^κ) for the κ̂-rows with the fusion of [FR] §5

*Coordinator request of about 18:15: make the top's late anti-tags, which kill the private critical points in the
<_m-cone, PROVED with the fusion of [FR] §5 (= [G] 8.25B). The model is W_η[P^η × R^{η,τ}], and V* below means that
model. To avoid a clash with the anti-tags τ, the type name of [G] 8.25.3 is written ϑ̇ here. Referee F's fixes are
applied.*

**Definition 3E.11A (R-anti-tags).**
- *The forcing.* R^{η,τ} is R^η with a larger entry at each vertex. A condition is a function s with
  dom s ∈ [λ]^{≤η}. For v ∈ dom s the entry is s(v) = (⟨π_m(v)⟩_m, τ′_v, τ_v), where:
  - ⟨π_m(v)⟩ is R^η's entry, with R^η's index set (J* = [2, ω) in [FR]). "r^R(v)(m)" now means its π_m-component;
  - τ′_v: v → ω;
  - τ_v: ⋃_{j≥2} {j} × ω_j → ω.

  Each entry is a complete value, as in R^η, and the order is extension.
- *The rows Φ^{κτ}.* These are the κ̂-rows of 3E.8A with one more component:
  - R^{κτ}_j(v)(ζ) = 2·⟨R^{κτ}_{j−1}(v)(κ^j_v(ζ)), E^{j−1}_v(ζ), i, T^j_v(ζ), τ_v(j, ζ)⟩ + 1 on copy positions.
    T^j_v(ζ) is read from Φ^{κτ}. The upper parts and the parity range are unchanged. The 5-tuple code is injective
    on ω⁵.
  - F^{κτ}_a(c) = ⟨Φ(a)(ψ_a c), Φ^{κτ}(a)(ψ_a c), i, Φ^{κτ}(a)(κ̂_i(c)), τ′_a(c)⟩ with i = lev(c, a), and
    z^{κτ}_a(c, ξ) = ⟨F^{κτ}_a(c), Φ^{κτ}(a)(ξ)⟩.
  - The tags depend on no level m.
- *Top rule (IK^κ).* The fusion of [FR] §5.4 is run unchanged, with R^{η,τ} in place of R^η. Its top condition
  r = (⋃_ν p^P_ν ∪ {(α, C_α)}, s ∪ {(α, θ*)}) gets the top entry (θ*, τ′_α, τ_α) instead, chosen as follows. Let Ar be
  the set of stages ν at which an attach at a vertex x_ν ∈ (w_ν, w_{ν+1}) ∩ dom p^R_{ν+1} took place.
  - For c < α: if c ∈ [w_ν, x_ν) for some ν ∈ Ar, then τ′_α(c) is the least n ≠ τ′_{x_ν}(c). Otherwise τ′_α(c) = 0.
  - For j ≥ 2 and ζ < ω_j: if ζ ≤ h_α(j−1) and ξ^α_ζ ∈ [w_ν, w_{ν+1}) for some ν ∈ Ar, then τ_α(j, ζ) is the least
    n ≠ τ_{x_ν}(j, ζ). Otherwise τ_α(j, ζ) = 0.

**Lemma 3E.11B (legality) [PROVED from [FR] §5.4 and [G] Lemma 8.8.0].**
- (a) R^{η,τ} satisfies Lemma 8.8.0 (a)–(d) verbatim.
  - A union of fewer than λ conditions is a function on ≤ η vertices.
  - Entries range over a set of size 2^η = λ, so |R^{η,τ}| = λ^η = λ (GCH).
  - The proofs of (b)–(d) use only these two facts and the product with P^η.
  - Conditions are coded by η-sequences, so P^η adds none.
  - So [G] §8.15 (d)'s placement of R^η in 𝔻4, [G] 8.25A–B, [FR] Prop F.8 (b) and [FR] §§5.3–5.5 hold verbatim for
    R^{η,τ}. Stability sets, tasks, Raise, the domain step and [FR] 5.5 read R only through π_m. τ reaches the
    fusion only through the Opponent's names, which are arbitrary anyway (referee F).
- (b) (IK^κ) is well defined and r is a condition below every p_ν.
  - The intervals [w_ν, w_{ν+1}) are pairwise disjoint. So each c, and each (j, ζ) through its node ξ^α_ζ, meets at
    most one ν ∈ Ar, and at most one value is forbidden.
  - For ν ∈ Ar, p_{ν+1} decides the whole entry of x_ν, because x_ν ∈ dom p^R_{ν+1}. For a pattern-task stage this
    holds because the witness forces π_m(x_ν) = β, and p_{ν+1} ≤ that witness ([FR] 5.4).
  - α ∉ dom s ([FR] 5.4, Top). So s ∪ {(α, (θ*, τ′_α, τ_α))} is a condition. The rule is computed in W_η from
    ⟨p_ν, x_ν : ν < ℵ_ω⟩ and C_α, and h_α and ξ^α_ζ are computed from the P-part of r.
  - In version (L), θ* is chosen after the recursion. The top entry is placed then, with τ_α. τ_α does not depend
    on θ*, and D_m does not depend on τ_α, so the order is consistent.
  - Ar also contains colour-task capture stages. That is harmless.
- (c) The verification of [FR] 5.5 / [G] 8.25B is unchanged.
  - It uses only r ≤ p_ν and r ≤ q*_n, the P-part, and π(α) = θ*. So (r′, α) still witnesses κ ∈ V^m(θ*, j) for
    every r′ ≤ r.
  - The type of α is decided by some r′ ≤ r after τ_α is fixed. Names may read τ_α; the density argument works
    against all names.

**Lemma 3E.11C (nothing is lost) [PROVED from 3E.8B, 3E.8D and [EHF] 2B.1].** 3E.8B, 3E.8D (c) and Theorem 3E.8E
hold verbatim for Φ^{κτ}, with Clean^κ read for Φ^{κτ} (A^{κτ}, J^{κτ} in place of A^κ, J^κ). So does Theorem 8.24H*,
with (Clean^{κ,joint}) for Φ^{κτ} as its open input.
- The decoders of 3E.8B (i) become p_j(2·⟨a, e, i, t, n⟩ + 1) = 2·p_{j−1}(a) + 1, which gives A^{κτ} ⊆ A and
  J^{κτ} ⊆ J.
  - For A^{κτ} ⊆ A^κ and J^{κτ} ⊆ J^κ use the recursive decoder
    q_j(2·⟨a, e, i, t, n⟩ + 1) = 2·⟨q_{j−1}(a), e, i, q_{i+1}(t)⟩ + 1, with t ↦ 0 if i = j − 1. It is well founded
    because i + 1 ≤ j − 1.
  - Alternatively, 3E.8B (ii) and 3E.8D (a) re-prove verbatim (referee F).
- 3E.8D (c) reads the first, level and T-components of copy values, and the κ̂-, level and ψ-components of F. The
  τ-components are not read.
- Addresses addr*_v, folds and patterns read u_v through addresses and ψ_v, not through row values (8.24F; [G]
  8.25E's proof). τ enters only row values, like the d^j_ζ of [EHF] 2B.1, so map_v and 2B.1 are unchanged.
- Rows stay ω-valued, and τ_v is decided by every condition with v ∈ dom s. So the moves are fixed names in V*, and
  [G] 8.25E's "legitimate fixed moves" bullet applies verbatim.

**Theorem 3E.11D (the private kill) [PROVED modulo 3E.8D (a), (b), 3E.8G (a) (refereed, D), 3E.11B, 3E.11C, the
5-code injectivity, [COF] Lemma 6.5 (ii), (d) as used in [FR] 5.4, and [FR] 5.4's invariant dom p^R_ν ⊆ w_ν;
referee F].** Work in W_η with P^η × R^{η,τ} and the fusion of
[FR] §5.4 with (IK^κ), in either version of [G] 8.25B. Let m ≥ 2, let ν ∈ Ar ∩ B_m be a limit, let x = x_ν with
(x, α) ∈ T^M (in particular an H-edge with lev(x, α) = m + 1), and suppose w_ν <_m x. These conditions hold for the
arms of live tasks adjacent to the top ([FR] 5.5). Then r ⊩ Clean^κ(x, α) for Φ^{κτ}.

*Proof.*
- *Setting.* ν is a limit, so C_{w_ν} = {w_μ : μ < ν} = C_α ∩ w_ν by the limit rule ([COF] 6.5 (ii)). So w_ν ⊴ α.
  Also w_ν < x < w_{ν+1}, and r decides all walk data of vertices ≤ α and the entries of x and α.
  - So 3E.8G (a) applies: every critical node and every critical first coordinate of (x, α) lies in [w_ν, x).
- *First clause of Clean^κ.* Let c be critical. Then c ∈ [w_ν, x), so τ′_α(c) ≠ τ′_x(c) by (IK^κ). Hence
  F^{κτ}_x(c) ≠ F^{κτ}_α(c), so (c, ξ) ∉ J^{κτ} for every ξ, and c ∉ J¹(J^{κτ}).
- *Chains.* Let ζ_0 ∈ A^{κτ} lie in a block j_0 ≥ m + 2, with modified x-chain ζ_0, ζ_1, … (3E.8C). Suppose some
  standard step reads a critical node, and let k be the first such step.
  - *Claim:* for l ≤ k, ζ_l ∈ A^{κτ} lies in a block j_l ≥ m + 2 below both heights, and the node ξ_l read there is
    the same for x and α and has the same level for both.
  - For l = 0 this is 3E.8D (a), which does not use Clean^κ.
  - Step l → l + 1 for l < k. The step at ξ_l is standard, so i_l ≥ m + 1, and ξ_l is not critical, by the
    minimality of k.
    - If i_l ≥ m + 2, then ρ̄(ξ_l, x) = ρ̄(ξ_l, α) by 3E.8D (b).
    - If i_l = m + 1 for both vertices, the reads agree because ξ_l is not critical.
    - So ζ_{l+1} = ρ̄(ξ_l, x) is α's copy target as well. Both values at ζ_l are copy values, so equality gives
      equality of their first components: ζ_{l+1} ∈ A^{κτ}.
    - ζ_{l+1} is in a block ≥ m + 2 because the chain continues, so 3E.8D (a) applies to it.
  - At l = k, ξ_k is critical, so ξ_k ∈ [w_ν, x) ⊆ [w_ν, w_{ν+1}). Also ζ_k ≤ h_α(j_k − 1) and ξ^α_{ζ_k} = ξ_k.
    - So (IK^κ) gives τ_α(j_k, ζ_k) ≠ τ_x(j_k, ζ_k).
    - Both values at ζ_k are copy values, with different last components. So ζ_k ∉ A^{κτ}, a contradiction.
- *First coordinates of level ≥ m + 1.* Let c ∈ J¹(J^{κτ}). Equal F^{κτ} give equal levels i.
  - If i = m + 1, c is not critical, by the first clause. So ψ_x(c) = ψ_α(c).
  - If i ≥ m + 2, then ψ_x(c) = ψ_α(c) by 3E.8D (b).
  - The second components of F^{κτ} then give ψ_x(c) ∈ A^{κτ}, and the chain argument applies to it.
- Both clauses of Clean^κ hold. The combinatorial data (the critical set, the chains and the τ-values) are decided
  by r. The d^j-values are not, but the contradiction above is derived in every V*[G] with r ∈ G. So r forces
  Clean^κ. ∎

**Corollary 3E.11E (what is left of (Clean^{κ,joint})) [the implications PROVED from 3E.11C, 3E.11D, 3E.8E, 3E.8G
(b) and [F] 4.1 (iii); (Cap^{joint}_{<m}) and (Res^{joint}) OPEN; referee F].**
- (a) Consider **(Cap^{joint}_{<m})**: there is an infinite I_c ⊆ [2, ω) such that, for every type name ϑ̇ and p_0,
  the fusion of [G] 8.25B with (IK^κ) can be run below p_0 with the following property. If r′ ≤ r decides
  k̇(α) = κ (k̇ the label part of ϑ̇) and m = n(κ), then every live task (2, m, κ, β, j) with β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m has an arm x_ν
  at a limit stage ν with w_ν <_m x_ν.
  - (Cap^{joint}_{<m}) implies (Clean^{κ,joint}) for Φ^{κτ}.
  - Hence, by Theorem 8.24H* (3E.11C), Row wins 𝔊^{T,W}_η with the fixed rows Φ^{κτ} in
    V* = W_η[P^η × R^{η,τ}], and Opponent has no winning strategy in W_η⁺. This is modulo 8.24H*'s other listed
    inputs.
  - In (L) read "∩ D_m" in the task condition. The statement as written is stronger, so this is harmless.
- (b) Without the finer cone, (IK^κ) still kills every critical point in [w_ν, x_ν) for every arm at a limit stage.
  - The only possible residue is the shared set S_ν(x) of 3E.8G (b), below w_ν, with ω_m ≤ ρ̄(·, w_ν) ≤ ρ̄(w_ν, x)
    for nodes and the ρ-form for first coordinates.
  - So (Clean^{κ,joint}) for Φ^{κτ} follows from the weaker **(Res^{joint})**: the same as (Cap^{joint}_{<m}), except
    that the arm x_ν need only satisfy that no critical point in S_ν(x_ν) is in J¹(J^{κτ}) or is read by a standard
    step of the x-chain of a point of A^{κτ}.
  - If w_ν <_m x_ν, then S_ν(x_ν) = ∅ ([F] 4.1 (iii)). So (Cap^{joint}_{<m}) ⟹ (Res^{joint}).
  - 3E.8G (b) is stated for §8.8's arms. It transfers, because its proof uses only w_ν ⊴ α and w_ν <_{m+1} x.
- (c) What moves where. (Cap^{joint}_{<m}) is a capture statement, so it goes to p1175guess, which owns Lemma 8.8 and capture.
  (Res^{joint}) is the Row-side alternative at the shared level-(m + 1) cross-reads of 3E.8F, and 3E.8I explains why
  spreading and pattern reads do not settle it.

**Remark 3E.11F (one anti-tag suffices; after [OPP8] Prop 8.1) [PROVED from [OPP8] Prop 8.1 (d), (e) (refereed there)
and 3E.11D's proof; the re-proof for the smaller rows is written out here].** Keep only the copy-position anti-tag
τ_v, and drop τ′ from F^{κτ}.
- *The rule.* (IK^κ) on nodes already forbids τ_α(m + 2, ζ) = τ_{x_ν}(m + 2, ζ) at each ζ = ht_{m+1}(ξ) with
  ξ ∈ [w_ν, x_ν) ∩ pred_{m+1}(α). At such ζ, ξ^α_ζ = ξ and ζ ≤ h_α(m + 1).
- *The two readings.* By [OPP8] 8.1 (d), (e), Clean^κ(x_ν, α) follows once Φ^{κτ} separates x_ν from α on
  K_{x_ν α} ⊆ κ̂_{m+1}[[w_ν, x_ν) ∩ pred_{m+1}(α)]. This covers both critical nodes and critical first coordinates:
  - a critical first coordinate c has the fourth F-component Φ(·)(κ̂_{m+1}(c)), which reads block m + 2;
  - a critical node ξ is read at κ̂_{m+1}(ξ) itself from block m + 2, or through the T-tag from higher blocks.
- *Why the rule separates.* Every ζ ∈ K_{x_ν α} is a copy position of block m + 2 for both vertices, at which both
  read the same node ([OPP8] 8.1 (d)). So the two copy values at ζ contain τ_{x_ν}(m + 2, ζ) ≠ τ_α(m + 2, ζ), and
  they differ.
- *The transfer.* [OPP8] 8.1 is stated for Φ^κ. For Φ^{κτ} (without τ′) its proof goes through verbatim, as
  3E.11C's does: agreement of Φ^{κτ} implies agreement of all Φ^κ-components, and the extra component only
  separates more.
- So Theorem 3E.11D holds with the single anti-tag τ_v, used only in block m + 2 for the level m that is in play.
  The proof above, with τ′, is kept because it does not depend on [OPP8].
- Neither version changes §3F.

### 3E.9 What remains (update of 3D.5, after the scope change to [G] 8.24H)

- **(R0)** is discharged (3E.1, 3E.2, Corollary 3E.2′, in L[K] and in W_η by 3E.3). By the coordinator's scope
  change, [G] 8.24H does not need it. It re-enters only through the private kill of 3E.8G, and there only (IK)'s
  interval form is used, which needs no (Sp).
- **(R1.2) / (Clean_m), Row side.** Four steps are PROVED.
  - The ℵ_1-point incoherence that 3D.2′ (c) forces is removed by level tags (3E.4 (c)).
  - With the κ̂-rows, (Clean_m) in 8.24H may be weakened to (Clean^κ_m) (Theorem 3E.8E). This holds for one fixed
    row family at every m at once.
  - The only incoherence (Clean^κ_m) still forbids is the *critical residue*: level-(m + 1) nodes with differing
    ρ̄-reads, and level-(m + 1) first coordinates with differing ψ (3E.8F). There, agreement is a cross-read of two
    matrix rows at two different coordinates.
  - For arms in the <_m-cone of a limit stage node, the critical residue is private (3E.8G (a)). The top's late
    anti-tags kill it: this is Theorem 3E.11D, in W_η[P^η × R^{η,τ}] with [FR] §5's fusion. So (Cap^{joint}_{<m})
    implies (Clean^{κ,joint}) for the rows Φ^{κτ} (Corollary 3E.11E).
- **[F14] J5, J7 (3E.10).**
  - The constant-region mechanism is PROVED, and whether it occurs for matching arms is OPEN. The κ̂-rows are
    immune to it.
  - 3D.2 holds in W_η for [FR] §5's fusion. So "Inc* ≠ ∅" holds in 𝔻4, and ⊴-arms are not live there.
- **What is missing.** For every m in an infinite set I_c, jointly in 8.24C's single fusion, at least one of the
  following:
  - **(Cap_{<m})**: capture of the pattern tasks in the <_m-cone of limit stage nodes.
    - It needs stability of ℵ_{m+1} monotone maps in the order refined by <_m.
    - Lemma 8.8's chain method cannot give this, because |pred_m(z)| ≤ ℵ_m for every node z.
    - It is neither refuted nor proved.
  - **Row-side avoidance of cross-reads** at the shared critical set of 3E.8G (b), which has size ≤ ℵ_m. This is
    [F13] I6's shifted (Diff), now confined to level m + 1. The transitions cannot be fixed in A(θ) (3E.6 (c)).
  - **Top-side avoidance** there. By Lemma 3E.4′ this needs a cone property of the arms, with 8.21E as the
    obstruction.
- *Corrections made after referee B:*
  - "exactly" and "the level-≤ m residual become coherent" are replaced by "pull-back points with a common map, plus
    the fold for blocks < m";
  - 3D.4 (a) covers only choices on the parity / differ-everywhere relations;
  - 3D.1′'s conclusion is HEURISTIC;
  - "uniform reading" in 3E.5′ means a reading into D whose fibres are < ℵ_m on every <_{m+1}-chain.
- *Correction after referee C:* (Cap_{<m}) implies (Clean^{m+1}_m) only together with the pattern part of LIVE^ex.
  In 8.24H's framework the pattern is part of the task (3E.8G, consequences).
- **(R1.3)** is not treated here; see [F13] I4′, [EHF] and [G] 8.24G.
- **Net answer to (2).** Parity is not the only way.
  - Level tags, the E-tags and the κ̂-tags turn every incoherent agreement into absolute agreement, except at level
    exactly m + 1 with differing reads.
  - What is missing is one statement about the fusion, (Cap_{<m}), or one about cross-reads of matrix rows. Both
    are open.

## 3F. FABLE15's (In3): the capture inside ⊑_m

*Coordinator request of about 18:30. [F15] = IDEAS-FABLE15.md (unrefereed), L1. L1 proposes a diagonal
system ⟨t_θ : θ < ω_{m+1}⟩ of ⊑_m-decreasing triples, each stable only for ℵ_m maps, and starts the level-m capture
at t* := t_{θ*}. Its input (In3) asks that [FR] 5.4's capture, with Raise ([COF] 10.3), run verbatim inside
⊑_m.*

*Notation.*
- (q′, y′, g′) ⊑_m (q, y, g) iff q′ ≤ q, g′ ≥ g on I_m, and y = y′ or y <_m y′ ([F15]; 3E.5″).
  - ⊑_m is transitive because <_m is a tree order (LIT-ρ (b)).
  - On nodes it is GUESS's ≤_{m−1}.
- V^{<m}_t(·) is a task map as in [F15]: witnesses (r, v) with r ≤ q, y <_m v ≤ γ_r, the threshold clauses
  min C^{(i)}_{h_v(i)} > g(i) on I_m, and r forcing the task's type, π_m(v) = β and the fold and pattern data.
  - These maps are ⊑_m-monotone: from t′ ⊑_m t and y′ <_m v we get y <_m v, and g′ ≥ g.
- The fusion is [FR] §5.4 with the tasks of [G] 8.25B / [F15] L1.
  - In the capture clause, A^{<m} is the set of h_v↾I_m with some r ≤ p and w <_m v ≤ γ_r forcing the type.
  - Its ⊑_m-stable triple is t* = (q*, y*, g*).

**Lemma 3F.1 (the staircase interface) [PROVED from [COF] 6.5 (ii), the attach at p_0, LIT-ρ (b) and the walk
formula; referee G].** Suppose
the staircase has consecutive values ρ(y*_k, y*_{k+1}) = 0, with y*_m = y_{t*} at the levels m ∈ I_c. This is (St).
Then:
- (a) ρ(y*_m, α_0) < ω. As in 3E.5″ (c), the walk from α_0 gives tp(C_{α_0} ∩ y*_m) < ω and tail terms at most
  the consecutive values.
- (b) ρ(y*_m, w_ν) < ω_m for every limit stage ν. Indeed ρ(α_0, w_0) = 0 (the attach at p_0), and ρ(w_0, w_ν) = 0,
  since w_0 = min C_{w_ν} by the limit rule. Apply LIT-ρ (b) twice.
- (c) ρ(y*_m, α) < ω_m, because ρ(w_0, α) = 0 (w_0 = min C_α).
- (d) (St) holds for [F15] L1's construction as stated, if (In1) and (In2) deliver their two ρ-clauses.
  - The ρ-clauses are ρ(b_θ, y_{t_θ}) = 0 and 0 ∈ D_θ.
  - With them, ρ(b_0, b_θ) = 0, because b_0 = min C_{b_θ}, and ρ(b_0, b_{θ+1}) = 0 by LIT-ρ (b).
  - So ρ(y_{s_0}, y_{t_{θ*}}) = 0, and the levels after t* start from an attach with ρ = 0.
  - The first link, ρ(y*_{m−1}, y_{s_0}) = 0, is 8.8 (E).

**Proposition 3F.2 ((In3) at limit stages) [PROVED modulo (St), [F15]'s stability of t* for the live task maps,
task membership in M′^{(m+1)} (step (4)), [COF] 10.3, 6.5, SCP_δ (e) as used in [FR] 5.4, and [F] 4.1 (ii);
referee G].** Let ν ∈ B_m be a limit stage whose task is a
live level-m task stable at t*. Then [FR] 5.4's capture clause runs with <_m in place of <_{m+1} throughout. It
gives an arm x_ν with w_ν <_m x_ν, and ρ(w_ν, w_{ν+1}) < ω_m. At the end, (r′, α) witnesses the top's membership in
V^{<m}_{t*}(θ*, ·). Every use of <_{m+1} in [FR] 5.4–5.5, in order:
- (1) *y* vs the stage node.* [FR] has y*_m <_{m+1} w_ν. Here y* <_m w_ν, by 3F.1 (b). This is the only step that
  needs ν to be a limit.
- (2) *Raise.* [COF] 10.3 with y = w_ν and the given bound h ∈ ∏ ω_{i+1} gives q ≤ p_ν with top z′,
  ρ(w_ν, z′) = 0 and h_{z′}(i) > h(i) on J. (The bound is written h, not f, to avoid a clash with L1's fold f.)
  - ρ = 0 is below every ω_i. So (q, z′, g′) with g′ = max(g*, h) satisfies (q, z′, g′) ⊑_m t*.
  - The reasons: q ≤ p_ν ≤ r_δ ≤ q*; ρ(y*, z′) ≤ max(ρ(y*, w_ν), 0) < ω_m; g′ ≥ g*.
  - Raise needs no change: it already gives ρ = 0.
- (3) *Stability.* k ∈ V^{<m}_{t*} = V^{<m}_{(q, z′, g′)}. So some r ≤ q and v with z′ <_m v ≤ γ_r satisfy the
  thresholds and force the type.
  - Then w_ν <_m v, because ρ(w_ν, v) ≤ max(0, ρ(z′, v)) < ω_m.
  - Also h_v(i) > h_{z′}(i) > h(i) for i ∈ I_m, because z′ <_i v for i ≥ m ([F] 4.1 (ii)).
  - So A^{<m} is large-min-C cofinal on I_m.
- (4) *Membership.* A^{<m} is definable from p_ν, w_ν, the type name, the task, <_m and P × R. So it is in
  M′^{(m+1)}, as in [FR] 5.4, provided the task is.
  - L1's tasks carry a pattern p̄, not only ordinals, so [FR] 5.3's "entries in δ ∪ ω_{m+1}" does not apply
    verbatim.
  - Either index p̄ by an ordinal through a ◁-least enumeration in x, as 8.25B does with e^m_β, or put θ*, J_{βθ*}
    and the fold names in x (version (E)) and use |Pat(Ω(J))| = ℵ_m (GCH) with elementarity (referee G).
- (5) *Capture.* SCP_δ (e) gives the least ζ ∈ B_m with t_ζ ∈ A^{<m}. The ◁-least witnesses r, x_ν ∈ M′^{(m+1)} have
  w_ν <_m x_ν.
- (6) *Domain step and attach.* These are verbatim, and give ρ(x_ν, w_{ν+1}) = 0. So
  ρ(w_ν, w_{ν+1}) ≤ max(ρ(w_ν, x_ν), 0) < ω_m < ω_{m+1}, which is [COF] 6.5 (i).
- (7) *Verification.* r′ ≤ r ≤ q*, y* <_m α by 3F.1 (c), α ≤ γ_{r′}, and min C^{(i)}_{h_α(i)} > ĝ(i) ≥ g*(i) on I_m.
  - The last inequality holds because ĝ is chosen after the staircase and dominates its triples, t* included. g*
    lies in ∏ ω_{i+1} by construction.
  - So (r′, α) witnesses κ ∈ V^{<m}_{t*}(θ*, p*, f*) in version (E). This is membership, not stability, and it
    needs no stability of t* for the full-pattern maps.
- (8) *Level and edge.* These are verbatim ([FR] 5.5).
  - ρ(x_ν, α) ≥ ν + 1 > ω_m ([COF] 6.5 (d)).
  - ρ(x_ν, α) ≤ max(0, ρ(w_{ν+1}, α)) < ω_{m+1}.
  - The H-edge holds by h_{x_ν}↾I_m = t_ζ.
  - So the arm has level m + 1 with the top, and lies in the <_m-cone of w_ν only.
- F1_m is not used anywhere in the capture. It enters only the stabilisation ((In1), (In2)), not the fusion. The
  fusion's limits are [COF] 6.5 (ii), not triple lower bounds.

**Where the capture leaves ⊑_m [the bound PROVED; actual failure not claimed].** Only at successor stages can the
capture leave ⊑_m.
- Let ν = μ + k with μ a limit and k ≥ 1. Then ρ(w_0, w_ν) ≤ max over l < k of ρ(w_{μ+l}, w_{μ+l+1}), by LIT-ρ (b)
  and ρ(w_0, w_μ) = 0.
  - Since ρ(x_μ, w_{μ+1}) = 0, LIT-ρ (b), (c) give ρ(y*, w_{μ+1}) = ρ(y*, x_μ), which only
    ρ(w_μ, x_μ) < ω_{m+1} constrains. So failure is possible but not forced (referee G).
- A colour task (0, m, k′) at a stage of B_m captures with <_{m+1} only ([COF] 6.6). So do 8.25B's own
  (2, m, …) tasks, if they are kept next to L1's. After it, the available bound
  on ρ(w_μ, w_{μ+1}) is < ω_{m+1}. So step (1) is not available at the later successor stages of the same ω-block.
  Whether it actually fails there depends on the walk, and I do not claim that it does.
- Limit stages are unaffected, since ρ(w_0, w_λ) = 0 whatever happened before.

*Fix [PROVED].* Let the bookkeeping give every task of X to a limit stage.
- Use the bijection ξ ↦ ω_n + ω·ξ between ω_{n+1} and the limit stages of B_n, with the same pairing π_n and the
  same e′.
- Successor stages get a null task, "attach at w_ν with ρ = 0", which is [FR] 5.4's "any other task" clause.
- Nothing in [FR] 5.3–5.5 or [G] 8.25B uses which stages carry tasks. Each stage has one task, and Remark 5.2's
  ℵ_{m+1} copies (ι < ω_{m+1}) now run at ℵ_{m+1} distinct limit stages.
  - ω·π⁻¹(ξ, β) ≥ ξ, so the property "the task is drawn from M′_ξ with ξ ≤ the stage" and the limit regularity
    argument survive.
  - SCP_δ (e) does not depend on the stage, and the null stages attach with ρ = 0, so [COF] 6.5 (i) holds there.
  - The (1, f) tasks stay cofinal, so the heights are unchanged. B_pre is unchanged (referee G).
- The arms are then at limit stages, which is also what 3E.11D needs.

**Corollary 3F.3 ((In1) is Lemma 8.8 one level down) [PROVED from [G] Lemma 8.8 (refereed, Referee 4) at level m − 1,
for m ≥ 2; referee G].** On nodes, ⊑_m is ≤_{m−1}. A ⊑_m-monotone map with values in P(ω_{m−1}) and threshold clauses on I_m is
≤_{m−1}-monotone on level-(m−1) triples: ignore g(m), since I_m ⊆ I_{m−1}. So Lemma 8.8 at level m − 1 gives what
(In1) asks. For ℵ_m such maps and a triple t, some t′ ⊑_m t is stable for all of them, with ρ(y_t, y_{t′}) = 0
(8.8 (E)).
- *Lifting.* Lift a level-m triple to level m − 1 with g(m) := 0. Stability comes back: for t″ ⊑_m t′, extend g″ by
  g̃′(m). That gives a ≤_{m−1}-extension of the lifted t′, so F(t″) = F(t′) (referee G).
- 8.8 needs y_t = γ_{q_t}. L1's s_θ satisfy this; otherwise attach first.
- The forcing is P^η × R^{η,τ}. 8.8 uses only the < λ-closure of the R-factor, which R^{η,τ} has (3E.11B).
- The chain steps use F1_{m−1} ([F] 5.6), and the top at ω_m is 8.8 (C) with ω_m for ω_{m+1}.
- [F15]'s labels k < ω_{m−1} are what make the values lie in P(ω_{m−1}).

**Consequence [conditional: on [F15] L1's Proposition (unrefereed here), (In2), and (M1)–(M2) for the
fold-augmented 𝒜; referee G's fixes applied].** Let [F15] L1's system exist, as stated. (In2), the F1 variant with
□_{ℵ_m}-ladders, is p1175adg's. L1's core is p1175guess's.
- Then 3F.1–3F.3 give (In3) and (In1). Every arm of the selected task (m, κ, f*, β, p*↾Ω(J), ι) lies at a limit
  stage with w_ν <_m x_ν.
- This is not literally 3E.11E (a)'s (Cap^{joint}_{<m}), which is stated for every live 8.25B task. It is what
  8.24H* uses. 8.24H* needs only the selected task, as in 8.25.3, and L1's arms give what it needs:
  - label κ, π_m = β, {β, θ*} ∈ H_m;
  - fold f*, and pattern equal to p* on Ω(J_{βθ*});
  - level m + 1 and the H-edge.
- 3E.11D applies to L1's modified fusion. Its proof uses only that ν is a limit, w_ν <_m x, (x, α) ∈ T^M, (IK^κ)
  and the dom invariant, and all of these survive. So these arms are Clean^κ with the top, and (Clean^{κ,joint})
  holds in the form 8.24H* uses.
- The joint form needs (St) at every m ∈ I_c at once, which 3F.1 (d) gives level by level.

## 3G. Fixed points: which pieces of the reply chain transfer, and the windowed tail kill

*Coordinator request of about 18:41, with the addendum of about 18:50 ([F16] = IDEAS-FABLE16.md, G1,
G2, N2). Sources used: [FR2] = ../../p1175h/notes/FREE2.md §§D, F, G; [COF] 6.3–6.5, 12.7–12.10, 13.6–13.8; README §§7.5–7.6,
8.5, 9.1 (Def 6.7.1, Lemma 6.8, Lemma 7.17, Theorem 7.18); [G] §8.24; [EH] §0. Labels as in the rest of this file.
[COF], [FR2] and README index blocks so that P_b has size ℵ_{b+1}. [G] §8.24 and 3E.8 use [F]'s indexing, in which
P_j has size ℵ_j. So [F]'s block j is block j − 1 here. I write everything in the COF indexing. Under it, the two
E-blocks of a star level m are P_m (the datum F^m, with b_m and C_m) and P_{m−1} (the slice σ^m). The first block
that reads nodes of level m + 1 is P_{m+1}.*

### 3G.0 Results

- **8.24H / 8.24H* do not cover fixed points as written.** [G] 8.24 is stated at ℵ_ω: J* = [2, ω), Lemma 8.1's
  rows, and "at other ℵ_δ nothing is claimed" (8.24C). This is [F16] G1 (c). Two steps fail verbatim at a fixed
  point η:
  - the windowed rows shift positions (3G.1, PROVED: w_ν is in the top's window of P_{m+1} and not in the arm's,
    for every limit-stage arm in the <_m-cone; so positions shift whenever X_{m+1}(x) ∩ (w_ν, x) ≠ ∅);
  - the level tag is not ω-valued ([F16] G2).
- **Cofinality ω: the Row-side reduction transfers, in a simpler form.** This is 3G.2–3G.5.
  - Restrict the star levels to an ω-sequence I and raise the window starts of the limit blocks above the star
    levels below them.
  - Then every block above m + 1 is aligned for level-(m + 1) pairs. The only incoherent node block, P_{m+1}, is
    killed on its whole tail [ζ_0, h′_x) by the top's anti-tags (IK) (**Theorem 3G.4**, PROVED modulo the cited
    inputs).
  - No κ̂-jump and no level tag are needed on nodes. First coordinates need one ω-valued tag, the I-tag.
  - So [F16] G2 is solved at these η. N2's first-coordinate residue is removed too.
  - **Corollary 3G.5:** (Cap^{sel}) at η ⟹ Row wins 𝔊^{T,W}_η with fixed moves in W_η[P^η × R^{η,τ}] ⟹ LH^0(η).
    The implications are PROVED modulo 3G.6's scope items, which include (M1)–(M4) at ordinal successor levels
    (used already in 3G.3). The hypotheses are open (referee H).
- **Item by item (3G.6).**
  - These transfer with the stated changes: (IK^κ) legality with R^x in the X-slot; 3E.8G (a); (St) (with
    ρ(y*_m, α_0) ≤ m·2 in place of < ω); (In3) at limit stages; (In1); the limit-stage bookkeeping.
  - (R0) and 3E.10C are not needed.
  - The κ̂-rows of 3E.8 are replaced, not transferred.
  - The scope of [EH] (M1)–(M4), [G] 8.25–8.26 and [ADG] §13 at ordinal successor levels is not re-checked here.
- **Uncountable cofinality (3G.7).** The node side transfers inside the intervals of the hybrid design, and at the
  full blocks of countable cofinality (SKETCH). Two residues are OPEN:
  - first coordinates, where the I-tag would be θ-valued;
  - nodes read in full blocks of uncountable cofinality, which exist iff θ = cf η ≥ ω_2.

### 3G.1 The setting, and what fails verbatim

*Setting.*
- η ∈ F with cf η = ω. The ground is as in [FR2] D.0: cases (i), (ii), or (iii) = W_η of 𝔻4 over L⁻.
- The design is a window design in the sense of [COF] Def 13.6:
  - P_pre and P_b (b ∈ B) with |P_b| = ℵ_{b+1}, window starts st(b) < b, and copy injections π_b with
    pairwise disjoint ranges (D1);
  - X_b(v) = {ξ < v : ω_{st(b)} ≤ ρ(ξ, v) < ω_b} and h′_v(b) = otp X_b(v).
- J* is the set of successors in J above j_0. For m ∈ J*, st(m) = m − 1, so X_m(v) is exactly the set of
  level-m nodes.
- The model is W_η[P^η × R^{η,τ}]. R^{η,τ} is [FR2] X.0's R^η = R^η_{J*} with 3E.11A's enlarged entries: τ′_v: v → ω,
  and τ_v on the copy positions ⋃_b {b} × ω_{b+1}. This is 𝔻4^R's X-slot ([FR2] X.1; README Prop 7.21) with
  anti-tags.
- Arms and the top come from the fusion of [FR2] D.4, run with the pattern tasks and the limit-stage bookkeeping of
  §3F. They are:
  - the ladder ⟨w_ν : ν < η⟩ = C_α, of type η;
  - arms x = x_ν ∈ (w_ν, w_{ν+1}) at limit stages ν ∈ B_m, so ν ≥ ω_m ([COF] 6.5 (d), as in 3F.2 (8));
  - w_ν ⊴ α (the limit rule, [COF] 6.5 (ii)).

*Three walk facts [PROVED, cofinality-free].* Let ν be a limit stage, w_ν ⊴ α, w_ν < x < w_{ν+1}, w_ν <_m x and
lev(x, α) = m + 1.
- (W1) For ξ < w_ν: ρ(ξ, α) = ρ(ξ, w_ν) and ρ̄(ξ, α) = ρ̄(ξ, w_ν). This is 3C.2 (b) / 3E.5″ (a): the walk from α to ξ
  reads only C_α ∩ (min(C_α ∖ ξ) + 1) = C_{w_ν} ∩ (min(C_{w_ν} ∖ ξ) + 1).
  - If ρ(ξ, x) or ρ(ξ, w_ν) is ≥ ω_m, then the two are equal. This is LIT-ρ (b), (c) with ρ(w_ν, x) < ω_m.
  - Hence a node ξ < w_ν has level ≥ m + 1 for x iff it does for α, and then ρ(ξ, x) = ρ(ξ, α).
  - Such nodes are coherent (3E.8G (a)): ρ̄(ξ, x) = ρ̄(ξ, α).
- (W2) For ξ ∈ [w_ν, w_{ν+1}): ρ(ξ, α) ≥ otp(C_α ∩ ξ) ≥ ν ≥ ω_m. So every ξ ∈ [w_ν, x) with ρ(ξ, x) < ω_{m+1}
  has lev(ξ, α) = m + 1, because ρ(ξ, α) ≤ max(ρ(ξ, x), ρ(x, α)) < ω_{m+1}.
- (W3) Therefore X_{m+1}(x) ∩ w_ν = X_{m+1}(α) ∩ w_ν, by (W1). Also X_{m+1}(α) ∩ [w_ν, x) ⊇ pred_{m+1}(x) ∩ [w_ν, x)
  ⊇ X_{m+1}(x) ∩ [w_ν, x), by (W2). (Equality in the first inclusion also holds, by LIT-ρ (c), but only ⊇ is used;
  referee H.)

**Proposition 3G.1 (the position shift) [PROVED from (W1)–(W3)].** In the setting above, let
ζ_0 = otp(X_{m+1}(x) ∩ w_ν).
- (a) w_ν ∈ X_{m+1}(α) ∖ X_{m+1}(x). Indeed ρ(w_ν, x) < ω_m, while ρ(w_ν, α) ≥ otp(C_α ∩ w_ν) = ν ≥ ω_m (the first
  term of the walk formula) and ρ(w_ν, α) ≤ max(ρ(w_ν, x), ρ(x, α)) < ω_{m+1} (LIT-ρ (b)). So if
  X_{m+1}(x) ∩ (w_ν, x) ≠ ∅, the ζ_0-th elements of X_{m+1}(x) and X_{m+1}(α) differ.
  - Then 3E.8D (a), "the node read at ζ is the same for x and α", fails for the windowed rows ([COF] 13.7 / [FR2]
    D.3) at the block P_{m+1}, which is the first block above the E-blocks.
  - The ℵ_ω proof therefore does not apply verbatim. This is not a claim that Opponent can use the failure.
- (b) For every ζ with ζ_0 ≤ ζ < h′_x(m + 1), the ζ-th element of X_{m+1}(α) lies in [w_ν, x).
  - *Proof.* S := X_{m+1}(α) ∩ x contains T := X_{m+1}(x) (by (W3)). S ∩ w_ν = T ∩ w_ν has order type ζ_0.
  - So for ζ_0 ≤ ζ < otp T, the ζ-th element of S is ≥ w_ν, and it is ≤ the ζ-th element of T, which is < x. ∎
- (c) *The level tag.* In [COF] 12.7's design a limit block k ∈ (s_n, s_{n+1}] has st(k) = s_n. So it reads nodes of
  every level in (s_n, k]. For k ≥ s_n + ω_1 these are uncountably many levels, so the level tag of 3E.8A cannot
  be ω-valued there ([F16] G2; referee H's correction of "k ≥ ω_1").
  - Such blocks are misaligned for every level-(m + 1) pair with s_n < m + 1 ≤ k. They also read nodes of level ≤ m
    below w_ν, which (W1) does not make coherent.
  - Successor blocks are level-exact: X_{c+1}(v) is the set of level-(c + 1) nodes. So no level tag is needed
    there.

(b) is what makes a repair possible. On the tail [ζ_0, h′_x) of P_{m+1}, the top reads only nodes of the arm's
private interval [w_ν, w_{ν+1}). So the rule (IK^κ) already forbids agreement there.

### 3G.2 The I-windowed rows

**Definition 3G.2 (the I-windowed rows Φ^W, cf η = ω).**
- *Star levels.* Fix I = {m_0 < m_1 < ⋯} ⊆ J*, cofinal in η, with:
  - m_0 ≥ max(3, j_0 + 2);
  - m_n − 1 ∈ J* (so ℵ_{m−1} is regular);
  - m_{n+1} ≥ m_n + 3.

  Such an I exists in W_η. A recipe for every design ([OPP11] F3): m_0 is the least m ≥ max(3, j_0 + 2) with
  m, m − 1 ∈ J*, and m_{n+1} is the least m ≥ max(m_n + 3, e_{n+1}) with m, m − 1 ∈ J*, where (e_n) is [COF] 13.8 (c)'s
  cofinal sequence. In design (i), m_n = s_n + 3 works for every n, because s_{n+1} = ω_{s_n+1}. So I is definable
  from J and the design, which [FR2] D.4 puts into x and M′_0.
- *Raised window starts.* For a limit block k (a non-fixed limit or a fixed point), put
  st^I(k) := max(st(k), μ_I(k)), where μ_I(k) := max{m + 1 : m ∈ I, m + 1 < k} (and s_0 if there is none).
  - I ∩ k is finite, because I has order type ω and is cofinal in η. So μ_I(k) < k is defined.
  - Successor blocks keep st(c + 1) = c.
  - Restrict each π_k to [ω_{st^I(k)}, ω_k).
- *Rows.* The rows are built by recursion along the blocks.
  - Φ^W(v)↾P_pre ≡ 0.
  - On copy positions ζ < h′_v(b) (windows for st^I), with ξ the ζ-th element of X_b(v):
    R_b(v)(ζ) = 2·⟨Φ^W(v)(π_b(ρ̄(ξ, v))), E^b_v(ζ), τ_v(b, ζ)⟩ + 1.
  - On upper positions h′_v(b) ≤ ζ < ω_{b+1}: R_b(v)(ζ) = 2·⟨d^b_ζ(v), E^b_v(ζ)⟩.
  - d^b_ζ is [FR2] D.1's proper ω-colouring of H″_b↾{v : h′_v(b) ≤ ζ}, with h′ computed for st^I.
  - E^b_v = ⟨F^b_v, σ^{b+1}_v⟩ is [G] 8.24A's E-datum, read on all of ω_{b+1} as in [ADG] 11.2. F^b := 0 unless
    b ∈ I, and σ^{b+1} := 0 unless b + 1 ∈ I.
  - So P_m carries F^m (with b_m, C_m, H_m on ω_{m+1}) and P_{m−1} carries σ^m, for m ∈ I.
- *First components, with the I-tag.* For c < a, let i = lev(c, a), let n = n^I(c, a) be the least n with
  i ≤ m_n + 1, and let ε = ε^I(c, a) = [i = m_n + 1]. Put
  - K_a(c) := the coordinate ht_{m_n+ε}(c) of P_{m_n+ε}. It is defined because ht_j(c) < ω_{j+1} (LIT-ρ (a)).
  - F^W_a(c) := ⟨Φ^W(a)(ψ_a c), n, ε, Φ^W(a)(K_a(c)), τ′_a(c)⟩, and z^W_a(c, ξ) := ⟨F^W_a(c), Φ^W(a)(ξ)⟩.
  - ψ_a are the injections of CI_η ([E] Lemma 8.2), as in README Cor 8.9.
- *Targets* T^I_a := {b < a : {b, a} ∈ H, lev(b, a) = m + 1 for some m ∈ I, π_m(b), π_m(a) ∈ C_m,
  {π_m(b), π_m(a)} ∈ H_m}. *Commitments:* README Prop 8.8 / Cor 8.9 for the design (st^I, π).
- *Top rule.* (IK^κ) of 3E.11A, read for the windowed positions: τ_α(b, ζ) avoids τ_{x_ν}(b, ζ) when ζ < h′_α(b) and
  the ζ-th element of X_b(α) lies in [w_ν, w_{ν+1}), for ν ∈ Ar; τ′_α(c) avoids τ′_{x_ν}(c) when c ∈ [w_ν, x_ν).
- All entries are ω-valued. The tuple codes are injective on ω³, ω² and ω⁵. The rows depend on no single level m.

**Lemma 3G.3 (the design and the rows) [PROVED from [COF] 13.6–13.7, 12.8–12.9, [FR2] D.1–D.3, README Prop 8.8 /
Cor 8.9, and [G] 8.24B's proof; (c) and (d) also modulo (M1) and (M3) at ℵ_m for m ∈ I, a scope item of 3G.6
(referee H)].**
- (a) (st^I, π↾) is a window design, with U^I(l) ≤ U(l) for every successor l.
  - (D1): the domains only shrink.
  - (D2): {b : st^I(b) < l} ⊆ {b : st(b) < l}.
  - So [COF] 12.8, Theorem 13.7 and [FR2] D.1 hold for it. D.1 uses only ht_b(w) ≤ ht_{st(b)}(w) ⊕ h′_w(b) and
    ω_{st(b)+1} ≤ ω_b, which hold for every st(b) < b.
- (b) *Alignment at star levels.* Let m ∈ I and l = m + 1. The only block b ≥ l with st^I(b) < l is b = l.
  - Successors c + 1 ≥ m + 2 have st = c ≥ m + 1.
  - Limits k > m + 1 have st^I(k) ≥ μ_I(k) ≥ m + 1.
  - So every code read in a block b ≥ m + 2 is ≥ ω_{st^I(b)} ≥ ω_{m+1}. In [COF] 12.9's allocation a code in
    [ω_j, ω_{j+1}) goes to a block P_{j′} with j′ ≥ j: j′ = j at successors and fixed points, and j′ = max(j, t(k))
    at non-fixed limits k ([OPP11] Lemma 11.1, fix F1). So their π_b-targets lie in blocks ≥ st^I(b) ≥ m + 1. So every node chain of a block ≥ m + 1
    passes through P_{m+1} and ends in P_m (referee H).
- (c) Φ^W maps H into N_η. For (x, α) ∈ T^I of level m + 1, |agree| ≤ ℵ_m and |J_{xα}| ≤ ℵ_m.
  - *Theorem B.* The decoder p(2·⟨a, e, t⟩ + 1) = 2·p(a) + 1, p(2·⟨d, e⟩) = 2d (by recursion along the blocks)
    maps Φ^W onto 13.7's rows for the design (st^I, π) with D.1's colourings. Equal Φ^W-values decode to equal
    values, so the agreement of Φ^W is contained in theirs, and Theorem 13.7 applies.
  - *The ℵ_m bound.* Run [FR2] D.3 (b)'s proof for Φ^W itself. Its steps are upper bounds, separations (parity,
    d-colours) and the closure [COF] 12.3, and the E- and τ-components only separate more. At P_m,
    A ∩ P_m ⊆ max(h′_x(m), h′_α(m)) ∪ S_{xα}, and |S_{xα}| < ℵ_m by [G] 8.24B (i)'s parity argument with (M1).
  - By (b), Mis(l) = {l}, and D.3's count of misaligned blocks is trivial.
  - The first component contains Φ^W(a)(ψ_a c). So J_{xα} ⊆ (ψ_x⁻¹[A] ∪ Δ′) × A, as in D.3.
- (d) 8.24B (i), (ii) hold at every agreement point of P_m and P_{m−1}, below the heights included.
  - Every ζ ∈ A ∩ P_m has ζ < β′ and b_m(ζ) ∈ J_{β′θ′}.
  - Every ζ ∈ A ∩ P_{m−1} with ζ < ω_m has (0, ζ) ∈ J_{β′θ′}.
  - This is 3E.8B (ii)'s proof, since the E-tag sits on every position of these blocks.
- (e) Commitments.
  - README Prop 8.8's W(u, r̄) is defined from the design alone (Z = ∅). Its covering holds for 13.7's rows with
    D.1's colourings (Remark 8.10), so it holds for Φ^W through the decoder of (c).
  - Cor 8.9 (a)–(c) hold for (z^W, T^I, 𝒲): no move is faulty, and every targeted pair is dangerous.
  - Remark 8.10's check of the E-data is the same.

*Proof.* (a), (b) and (d) are given above. For (c): every step of 13.7 and D.3 (b) is an upper bound on A, a
separation (parity, d-colours, the E-parts) or the closure [COF] 12.3. Each survives a refinement whose decoded
values are 13.7's. (e) is the same remark for the covering. ∎

### 3G.3 The tail kill

**Definition 3G.3′ (addresses and Clean^W).** Fix m = m_k ∈ I and a vertex v.
- *Chains.* For ζ in a block b ≥ m + 1 below v's height there, the step is ζ ↦ π_b(ρ̄(ξ^{v,b}_ζ, v)). Continue
  while the position is in a block ≥ m + 1 and below v's height. Stop in P_pre ∪ P_{≤m}, or above a height.
  - v's step map is injective: within a block because ζ ↦ ξ, ρ̄(·, v) and π_b are injective, and across blocks by
    (D1).
  - So addr_v(ζ) := (endpoint, length) determines ζ. There are countably many addresses per endpoint.
- *First coordinates.* For c < v:
  - if n^I(c, v) < k, or n^I(c, v) = k and ε = 0 (that is, lev(c, v) ≤ m): addr_v(c) = (n, ε, K, addr_v(K_v(c)));
    the case split is by (n, ε) alone, and (n, ε) is part of F^W;
  - otherwise (lev(c, v) ≥ m + 1): addr_v(c) = (ψ, addr_v(ψ_v c)).
  - Given v, n and ε, K_v is injective on pred_{m_n+ε}(v), which contains c.
- *Types.* The Z-zone is Z(v) = P_pre ∪ P_{<m−1} ∪ (P_{m−1} ∩ [0, h′_v(m − 1)]). An endpoint q in P_{m−1} above the
  height is E-typed with pull-back (0, q). An endpoint q ∈ P_m is E-typed with pull-back b_m(q) if
  b_m(q) ∈ D_{π_m(v)}, and dead otherwise, as in 3E.8E. Every other endpoint is dead.
  - |Z(v)| ≤ ℵ_{s_0+1} + |m|·ℵ_{m−1} + ℵ_{m−1} = ℵ_{m−1}, because m − 1 ≥ s_0 + 1 and |m| ≤ ℵ_{m−1}.
- **Clean^W(x, α)** holds iff both of the following hold:
  - every ζ ∈ A^W in a block ≥ m + 1 has addr_x(ζ) = addr_α(ζ), with an endpoint in A^W ∩ (P_pre ∪ P_{≤m}) and
    every intermediate point in A^W (referee H: a stop above a height must be excluded explicitly);
  - every c ∈ J¹(J^W_{xα}) has addr_x(c) = addr_α(c), with the endpoint and the intermediate points in A^W.

**Theorem 3G.4 (the windowed tail kill) [PROVED from 3G.1 (W1)–(W3), Prop 3G.1 (b), Lemma 3G.3 (b), [COF] 12.8,
3E.8G (a), 3E.11B (b), and the 5-code injectivity].** Work in W_η[P^η × R^{η,τ}] with the fusion of [FR2] D.4,
§3F's limit-stage bookkeeping and (IK^κ) as in 3G.2. Let m ∈ I, let ν ∈ Ar ∩ B_m be a limit, let x = x_ν with
w_ν <_m x, and let (x, α) ∈ T^I with lev(x, α) = m + 1 (for the arms of the capture this is 3F.2 (8); referee H).
Then r ⊩ Clean^W(x, α). The proof also uses [FR] 5.4's invariant dom p^R_ν ⊆ w_ν, through 3E.11B (b).

*Proof.* r decides the walk data below α, the entries of x and α, and the τ-values. The d-values are not decided,
but the argument below holds in every generic extension containing r, as in 3E.11D.
- *Blocks b ≥ m + 2.* These are aligned for the level m + 1 (3G.3 (b)). So by [COF] 12.8, below both heights the
  ζ-th elements of X_b(x) and X_b(α) coincide, and so do their codes. The copy targets are the same coordinate.
  - Equal copy values have equal first components, so the target is in A^W.
  - Above both heights d^b separates: lev*(x, α) = m + 1 ≤ b (D.1). Between the heights parity separates.
- *Block m + 1, positions ζ < ζ_0.* By (W3) both read the same node ξ < w_ν. It has level m + 1 for both, so it is
  coherent by (W1). The target π_{m+1}(ρ̄(ξ, ·)) ∈ P_m is common, and it is in A^W.
- *Block m + 1, positions ζ_0 ≤ ζ < min(h′_x, h′_α).* By 3G.1 (b), the ζ-th element of X_{m+1}(α) lies in
  [w_ν, x) ⊆ [w_ν, w_{ν+1}). So the top rule gives τ_α(m + 1, ζ) ≠ τ_x(m + 1, ζ).
  - Both values are copy values, whose last components differ. So ζ ∉ A^W.
  - Between and above the heights, parity and d^{m+1} separate as before.
- *Chains.* Every step from a point of A^W in a block ≥ m + 1 goes to a common coordinate in A^W, in a strictly
  earlier block. So the chain of x and the chain of α coincide. They stop in P_pre ∪ P_{≤m}, because a stop above
  a height in a block ≥ m + 1 is not in A^W. This gives the first clause.
- *First coordinates.* Let c ∈ J¹(J^W). Equal F^W give equal (n, ε), so the same case of the address applies to x
  and α.
  - c ∈ [w_ν, x) is impossible: the top rule gives τ′_α(c) ≠ τ′_x(c).
  - *Level ≥ m + 1, c < w_ν.* By 3E.8G (a) (the ρ-form for first coordinates), an incoherent first coordinate
    below w_ν has ρ(c, α) < ω_m, so level ≤ m. Hence ψ_x(c) = ψ_α(c). The first components give ψ(c) ∈ A^W, and
    the first clause applies to it.
  - *Level ≤ m.* K_x(c) = K_α(c) is the same coordinate ht_{m_n+ε}(c) of P_{m_n+ε}, with m_n + ε ≤ m. The fourth
    components give K(c) ∈ A^W. This is an endpoint.
  - Inverting the common address gives c for both vertices: inside pred_{m_n+ε}(x) ∩ pred_{m_n+ε}(α), or through
    the common ψ-value. ∎

*Remarks.*
- Nothing is critical any more. At ℵ_ω the incoherent nodes of level ≤ m are read in every block above m + 1, so
  κ̂ and the level tag are needed there. Here the level-exact successor windows and the raised starts keep them
  out of the blocks ≥ m + 1.
  - The level-(m + 1) nodes of the arm's interval are killed wholesale on P_{m+1}'s tail, not one critical point at
    a time.
  - P_{m+1} is a successor block, and its window is level-exact.
- The kill uses τ only in P_{m+1} (for the m in play) and τ′ on [w_ν, x). As in 3E.11B (b), each (b, ζ) and each c
  has at most one forbidden value, since α's read determines ν.
- τ′ is redundant ([OPP11] Remark 11.5, PROVED there). For c ∈ [w_ν, x), either c falls under the ψ-case (level
  ≥ m + 2 for both), or the I-tags differ (level ≤ m for x, m + 1 for α, by (W2)), or both levels are m + 1. In the
  last case K(c) = ht_{m+1}(c) ≥ ζ_0, and A^W ∩ P_{m+1} ⊆ ζ_0 by the block-(m + 1) step, which uses τ and not τ′.
- Endpoint types.
  - K(c) lies in P_{m_n+ε}. This is P_m (E-type, by 3G.3 (d)) if n = k and ε = 0. Otherwise m_n + ε ≤ m_{k−1} + 1
    ≤ m − 2, and it is Z-type.
  - This is where the gap m_{n+1} ≥ m_n + 3 is used. With a gap of 2, the K-target of the tag (k − 1, 1) would be
    P_{m_{k−1}+1} = P_{m−1}, whose positions carry σ^m, so it would be E-typed, not Z-typed. With the gap ≥ 3 no
    K-target of a lower tag meets the E-blocks P_{m−1}, P_m of the star level in play. Position chains from blocks
    ≥ m + 1 end in P_m (3G.3 (b)), so they do not meet P_{m−1} either. So the side condition of [EH] 2G (reserved
    targets must avoid the E-parts) holds at cofinality ω with no change (coordinator's note, about 20:05).
  - π_{m+1}-targets are in P_m. π_b-targets for b ≥ m + 2 may be in P_{m+1}, and then the chain continues there.

**Corollary 3G.5 (8.24D–H* at fixed points of cofinality ω) [the implications PROVED from 3G.3, 3G.4 and [G]
8.24F–G, 8.24H* as written; the hypotheses OPEN; the scope items of 3G.6 unchecked].** Replace in [G] §8.24–8.25:
- the rows by Φ^W, T^M by T^I and addr by 3G.3′;
- Clean by Clean^W;
- the star level by m(v) := min{m ∈ I : m ≥ n_0(k_v) + 1}, so that labels are < ω_{m−1}, as 3F.3 (In1) needs
  (referee H).

Then:
- (a) fold_m(v) has ≤ ω_m·ℵ_m^{ℵ_{m−1}} = ℵ_m values, because Z-type addresses are ≤ ℵ_{m−1}·ℵ0 and first
  coordinates add (n, ε) ∈ ω × 2. P_v is as in 8.24F. Lemma 8.24G holds with Clean^W, by the proof of 8.24G
  (3E.8E's typing).
  - (M4)-canonicity holds for the new addresses and the I-tag. They read only ⟨C_γ : γ ≤ v⟩, the design and I,
    and I ∈ M′_0 (referee H).
  - *Explicitly ([OPP11] fix F2 and Lemma 11.4).* In 8.24F the address pair of (c, ξ) ∈ D_v is
    (addr_v(c), addr_v(ξ)), with 3G.3′'s addresses; it determines (c, ξ) given v. 8.24G's first bullet becomes:
    "c ∈ J¹, so addr_x(c) = addr_α(c) by Clean^W, and the first or the fourth component of F^W puts the address's
    coordinate (ψ(c) or K(c)) into A^W". For level ≤ m, ψ_x(c) = ψ_α(c) may fail, and the proof does not need it.
- (b) Suppose **(Cap^{sel}) at η** holds: for every assignment and p_0 there is a run of [FR2] D.4's fusion with the
  pattern tasks, at limit stages, in which the selected task of each m ∈ I has an arm x_ν with w_ν <_m x_ν
  ([F16] G3's form, with I in place of [3, ω)). Then (Clean^{W,joint}) holds by Theorem 3G.4.
- (c) So Row wins 𝔊^{T,W}_η with the fixed moves (z^W, T^I, 𝒲) in W_η[P^η × R^{η,τ}], modulo 8.24H*'s other inputs
  read at η (3G.6).
  - Opponent then has no winning strategy in W_η⁺, by [G] 8.19B / [FR] F.3 (c) as in 8.24H*. (Superseded: the
    correct order, "rise, then descend", is Corollary 3H.7 / Lemma 3I.3, after [OPP10] Remark 10.3.)
  - This is LH^0(η) in 𝔻4^R with the τ-entries. The profile of P^η × R^{η,τ} at fixed points ((η + 1)-strategically
    closed, dense size λ) is [OPP11] Lemma 11.3 ([OPP10] 10.2A at cf-ω fixed points; fix F4). Literal (RL) at a fixed point asks for LH^glob in W_η[P^η]; read it
    through Remark 9.2′ ([F16] G5's closing (A)), or change the X-slot (closing (B)).

### 3G.6 Item by item, at fixed points of cofinality ω

| Item (ℵ_ω source) | At cf-ω fixed points | Label |
|---|---|---|
| (R0) = (Stat), (Sp) (3E.1–3E.3) | Not used by the chain ([F16] G7; 3E.9). Not transferred. | not needed |
| 3E.10C (3D.2 holds in W_η) | 3D.2 is an obstruction at level 1 only. Since I ⊆ [3, η), its W_η-scope is not needed | not needed |
| κ̂-rows, level tag, modified chains (3E.8A–E) | **Replaced** by Φ^W and 3G.4. The κ̂-jump and the level tag are not needed on nodes; first coordinates use the ω-valued I-tag | PROVED (3G.3–3G.4) |
| 3E.8G (a) (critical points below w_ν) | Verbatim: uses only w_ν ⊴ α, w_ν <_m x, (2.5) and [F] 4.1 (iii), valid at every ordinal level ([COF] 12.8) | PROVED |
| R^{η,τ} legality (3E.11B) | Verbatim with [FR2] X.1 (a): unions of < λ conditions, entries in a set of size 2^η = λ, the product with P^η; index set J*_η. The profile of P^η × R^{η,τ} is [OPP11] Lemma 11.3 (fix F4) | PROVED |
| (IK^κ) and the private kill (3E.11D, 3E.11F) | Replaced by the tail kill 3G.4, with τ used only on P_{m+1} and τ′ on [w_ν, x) | PROVED (3G.4) |
| (St) (3F.1) | (a) becomes ρ(y*_m, α_0) ≤ m·2 < ω_m. [COF] 6.4's limit rule gives C_{α_0} ∩ y*_m ⊆ {y*_n : n < m} ∪ {y_λ : λ < m}, of order type ≤ m·2. The tail terms are 0 if every link is 0, including the limit links y_λ → y*_λ (8.8 (E) at every level, which [FR2] D.4 uses). (b) and (c) need only < ω_m, so they hold verbatim | PROVED modulo zero links at limit levels |
| (In3) at limit stages (3F.2) | Verbatim: steps (1)–(8) are level-local. Raise is [COF] 10.3 / 13.11 / [TOWER] 10.3, 10.7, all with ρ = 0 ([FR2] D.4). Membership uses J = dom g ∈ M′_0 (D.4's fix), with I in x | PROVED modulo 3F.2's list read at η |
| Limit-stage bookkeeping (3F, Fix) | Verbatim, with ξ ↦ ω_n + ω·ξ at each level n ∈ J | PROVED |
| (In1) (3F.3) | Lemma 8.8 at level m − 1, a successor by the choice of I; [FR2] D.4 uses 8.8 at every level | PROVED |
| (In2) ([ADG] §13) | □_{ℵ_m} in 𝔻4 for every ℵ_m (from L, with cardinals preserved) is level-local | not re-checked (p1175adg) |
| [G] 8.26 (diagonal system, capture) | Level-local at m; uses (M2) at ℵ_m and (In1)–(In3) | not re-checked (p1175guess) |
| [EH] (M1)–(M4) at ℵ_m, m ∈ I | [EH] §0 states them "at every m ≥ 1, in every W_η". The argument is (M)_θ after F_θ, and the rest is ω_{m+1}-strategically closed. That is uniform in the regular successor θ = ℵ_m. Not re-checked for m ≥ ω | SKETCH (scope) |
| [G] 8.24C, 8.25A–B (F.4 and the fusion with pattern tasks) | [FR2] D.4 is F.4 at these η. The four places where G^{(m)} enters are replaced by H_m↾C_m, as in 8.24C | SKETCH (scope) |
| 8.24H* itself | Corollary 3G.5 | implications PROVED |

*Update (§3H).* The open rows of this table are closed in §3H (table 3H.9): (St), (In2), [G] 8.26, (M1)–(M4),
8.24C and 8.24F's count. 8.25A–B are not used.

*Update ([OPP11], round 17: §3G HOLDS WITH FIXES, wording only; fixes F1–F4 applied above).* [OPP11] Lemma 11.2: the
raised starts are a change of Row's strategy, not of the model. 𝔻4, W_η, H, R^η and the SCP proofs do not depend on
which window design the rows use, and README Cor 6.5, 7.16, [FR2] D.1–D.4 and README Prop 8.8 hold for (st^I, π↾),
since N^I(j) ≤ N(j). Lemma 11.4: the I-tag fits 8.24B/E/G and [OPP8] 8.1.

### 3G.7 Uncountable cofinality (hybrid designs)

*Setting.* README §7.6: θ = cf η > ω, s_0 ∈ [θ, η), and Lemma 6.8's hybrid design:
- a continuous cofinal c: θ → F ∩ (s_0, η);
- full blocks Z = {c_λ : λ < θ a nonzero limit}, so cf(c_λ) = cf λ;
- intervals I_ν = (c_ν, c_{ν+1}], each with a window design of [COF] 13.8 (c);
- full blocks have X_z(v) = pred_z(v), cumulative.

Every m ∈ J* is a successor with st(m) = m − 1 (README §7.6).

- *Star levels.* Take one m_ν ∈ J* inside each interval I_ν, with the side conditions of 3G.2. Raise the window
  starts of the windowed limit blocks k ∈ I_ν above m_ν + 1 to ≥ m_ν + 1.
  - Earlier star levels are ≤ c_ν ≤ st(k), so this is the finite max of 3G.2.
  - (D1), (D2) and (D3) are monotone, as in 3G.3 (a). [PROVED]
- *Windowed blocks.* For m = m_ν, every windowed block b ≥ m + 2 is aligned.
  - Blocks in I_ν: raised starts.
  - Blocks in later intervals: st ≥ c_{ν+1} ≥ m + 1 (README 7.17's outline).
  - So 3G.1 (W1)–(W3), Prop 3G.1 (b) and the P_{m+1}-part of 3G.4 hold verbatim. The diagonal ladder has type η,
    the top has cf α = θ, and limit stages still have w_ν ⊴ α (README 7.18). [PROVED]
- *Full blocks z > m + 1.* Positions are coherent (pred_z(x) = pred_z(α) ∩ x).
  - On [w_ν, x), α's read is the common node, so (IK) kills.
  - Below w_ν, nodes of level ≤ m for both are read there with possibly different codes. These are README 7.17's
    "only new term".
  - At ℵ_ω they would need κ̂ with the level. Here the levels below z are |z| many.
- *Full blocks of countable cofinality: a ladder tag [SKETCH].* Fix z_0 < z_1 < ⋯ → z with each z_n ∈ J* ∖ (I ∪ (I − 1))
  ([EH] 2G's side condition: P_{m−1} carries σ^m and P_m carries F^m, so a reserved piece must avoid both). Also
  fix, for each pair (z, n), a reserved piece Q_{z,n} ⊆ P_{z_n} disjoint from all π-ranges. This is possible: ≤ θ
  full blocks, θ < ℵ_{z_n+1} pieces, as in Lemma 6.8's (D1) count.
  - In z, at the position of ξ (lev(ξ, v) < z always, since levels are successors), put
    2·⟨0, E^z_v, n, Φ(v)(q_{z,n}(ht_{z_n} ξ)), τ_v(z, ·)⟩ + 1, with n least such that lev(ξ, v) ≤ z_n.
  - If the n's differ for x and α, the values differ. If they agree, the target is a common coordinate, injective
    on pred_{z_n}(v).
  - The target lies in P_{z_n}. If z_n ≥ m + 1, the chain continues there by the first clause of 3G.4. If z_n ≤ m,
    it is an endpoint of Z- or E-type.
  - The closure [COF] 12.3 applies, since the step map stays injective.
  - So these blocks join the first clause of Clean^W. I have not re-verified README 7.17's count for the modified
    full blocks in full, so this item is a SKETCH.
- **Residue 1 (OPEN): full blocks c_λ with cf λ > ω.** These exist iff θ ≥ ω_2.
  - Neither N2's bit (which needs a predecessor block) nor an ω-valued ladder index is available.
  - c_λ is a limit point of every star set that meets cofinally many intervals below λ. By Fodor, for every star
    set I cofinal in η this happens for stationarily many λ < θ of cofinality ω_1 [PROVED]: otherwise
    λ ↦ (the least μ with I ∩ c_λ ⊆ c_μ) would be regressive on a stationary set, hence constant there, and I
    would be bounded. So raising starts cannot make these blocks aligned.
  - The Remark under Residue 2 applies here too, with z = c_λ in place of η: an ω-valued tag that is a function of
    the level has a fibre cofinal in z.
- **Residue 2 (OPEN): first coordinates.** The incoherent first coordinates are those below w_ν of level ≤ m for
  both vertices (3E.8G (a)). They are not localised in [w_ν, x), so τ′ does not reach them.
  - The I-tag takes values in θ.
  - *Remark [PROVED, for the stated class only].* No tag that is a function of lev(c, ·) with values in ω works
    when the target block is chosen from the tag.
    - The tag cannot depend on the star level m, since the rows are fixed, and I is cofinal.
    - Equal tags must give the same target block j. The coordinate ht_j(c) must name c inside pred_j(v), and
      |pred_i(v)| can be ℵ_i, so j + 1 ≥ i for every level i in the fibre.
    - But some fibre of a map from the levels of η into ω is cofinal in η, because cf η > ω.
    - This excludes only level-function tags with fixed-block targets (referee H).
  - This is [F16] N2's first-coordinate residue, in the form it takes at cf > ω.
- *Counts at cf > ω ([EH] §2G, 2G.6; its referee 7 still running, so this is not yet an input).* Full blocks number
  ≤ θ ≤ ℵ_{s_0} < ℵ_{m−1}. So any tag at a full block that is invertible from (block, tag value) is count-safe: the
  ladder tag, κ̂-jumps with lev ≤ m, and full blocks of cofinality > ω. If this holds, Residues 1 and 2 are
  problems of the x/α clause only, not of the counts.
- Everything else in 3G.6 transfers as at cofinality ω. The staircase has limit levels of every regular cofinality
  < η, and 3G.6's (St) computation does not use the cofinality of the limits.

### 3G.8 Answers

- *[F16]'s question, "does 8.24H cover fixed points?"*
  - Not as written.
  - At cf-ω fixed points, with Φ^W, the Row-side reduction of 8.24 holds with no critical residue: Corollary 3G.5,
    modulo (Cap^{sel}) at η and 3G.6's scope items.
  - At cf > ω there are the two residues of 3G.7.
- *G2 (for the coordinator and the porting agent).*
  - (i) At fixed points of countable cofinality, nodes need no level tag: windowed rows with raised starts keep
    low-level nodes out of the blocks above m + 1, and (IK) kills P_{m+1}'s tail.
  - (ii) First coordinates need only the I-tag (n^I, ε^I) ∈ ω × 2, with K on the block m_n + ε. It needs only a
    star set of order type ω. **Conjecture (SKETCH, unchecked):** the same tag removes N2's first-coordinate
    residue at every non-fixed ℵ_δ with cf δ = ω (δ ≥ ω_1 included), combined with N2's telescoped bit for nodes.
    N2 is itself a SKETCH, and I checked the tag only at fixed points (referee H).
  - (iii) At cf > ω both the I-tag and N2's telescoping fail at limit points of the star set (Residues 1 and 2).
    That is where a new idea is needed.

## 3H. (Cap^{sel}) at fixed points of cofinality ω, and LH^0 there

*Coordinator request of about 19:30, with the port note of about 19:36 (EHFULL 2F.3′ (d)). Sources: [G] = GUESS
Lemma 8.8, 8.24C, 8.26A–D, 8.26.1A–D; [ADG] §13; [EH] = EHFULL.md §2F (Referee 6); [FR2] D.0, D.4, D.5
(referee F2); [T] = ../../p1175h/notes/TOWER.md 2.2; README = ../../p1175h/README.md (Def 3.3, Lemma 2.8, Prop 7.10 (b′),
§9.1, Theorem 7.11); [OPP10] = OPP10.md 10.2A, 10.2; §§3F and 3G of this file. The block indexing is
[COF]'s, as in §3G.*

### 3H.0 Results

- **Theorem 3H.6 (Row wins at cf-ω fixed points).** Let η be a fixed point of the ℵ-function with cf η = ω, in 𝔻4
  over L⁻. Then Row wins 𝔊^{T,W}_η with the fixed moves (z^W, T^I, 𝒲) of 3G.2 in V* = W_η[P^η × R^{η,τ}].
  - PROVED modulo the refereed inputs listed in 3H.8. The new steps are the port below, refereed by referee I
    (CORRECT WITH FIX, fixes applied; §6).
- **Corollary 3H.7 (the target).** LH^0(η) holds at every such η, in README's 𝔻4 with either fixed-point slot of
  [T] 2.2 (X_{η⁺} = P^η, or P^η × R^η by the 15:40 rule). PROVED modulo Theorem 3H.6 and the inputs in 3H.7's
  label. README Theorem 7.11 then gives the killer of η⁺.
- **The port note (Lemma 3H.1).** 3G's design does not have EHFULL 2F.3′ (d)'s problem. It has no jump step, every
  step type is injective across blocks, (S0) holds for 3G.3′'s Z-zone in [COF]'s indexing, and the x/α clause is
  Theorem 3G.4's chain clause. So it is an instance of EHFULL 2F.3″, and 8.24F's counts hold at every m ∈ I.
- **(Cap^{sel}) at η (Proposition 3H.5).** [G] 8.26A, 8.26B and 8.26D port level by level (3H.2–3H.4); 8.26C is
  not an input. The diagonal system at a
  star level m ∈ I uses:
  - (In1) = Lemma 8.8 at level m − 1;
  - (In2) = [ADG] 13.1–13.2 at the ordinal level m;
  - (M1)–(M2) at ℵ_m ([EH] 2F.1).

  The staircase now runs over all of J, and systems are inserted only at m ∈ I.
- **Scope items of 3G.6.**
  - (M1)–(M4) at ordinal levels: [EH] 2F.1–2F.2 (Referee 6).
  - [ADG] §13 at ordinal levels: Lemma 3H.2 (b), (c).
  - [G] 8.24C at η: Lemma 3H.3.
  - (St): the qualifier "zero links at limit levels" is discharged by 8.8 (E) at every level (3H.4 (c)).
  - 8.25A–B are not used ([G] 8.26.1's "not used" list).
  - Nothing in 3G.6 is left at SKETCH for cofinality ω.
- **Not covered.**
  - Fixed points of uncountable cofinality (3G.7's two residues).
  - Non-fixed ℵ_δ ≠ ℵ_ω (p1175port).
  - The grounds (i), (ii) of [FR2] D.0 (V[K] over L): the (M)-side there would need [EH] §3's L[K] line at ordinal
    levels, which I have not checked.

### Conventions at η, and the count

*One convention, as in [G] 8.26.1.*
- η ∈ F, cf η = ω, λ = η⁺. The ground is W_η of 𝔻4 over L⁻, that is, [FR2] D.0 (iii) in the setting of [T] 10.0 or
  10.7. L⁻ has no inaccessibles, so it has no weakly inaccessibles, and D.0's side condition holds at every such η.
- The forcing is V* = W_η[P^η × R^{η,τ}], with R^{η,τ} as in 3G.1 (index set J*, τ on the copy positions, τ′_v: v → ω).
- The rows are Φ^W, the targets T^I, the commitments 𝒲 (3G.2, 3G.3 (e)), and the addresses and Clean^W are those of
  3G.3′.
- The star set I is as in 3G.2, and I ∈ x ⊆ M′_0. The star level of a label κ < η is
  m(κ) := min{m ∈ I : m ≥ n_0(κ) + 1}, so κ < ω_{m−1}.
- fold_m and P_v are 3G.5 (a)'s. Their names are built from v and u̇ by (M4) ([EH] 2F.2).
- The thresholds are I_m = J ∩ (m, η) ([FR] §5's I_m = (m, δ)).
- Triples t = (q, y, g) have g ∈ ∏_{i∈I_m} ω_{i+1}. (q′, y′, g′) ⊑_m (q, y, g) iff q′ ≤ q, g′ ≥ g on I_m, and y = y′
  or y <_m y′.
- *The maps.* For m ∈ I, β ∈ C_m, J ∈ [D_β]^{<ℵ_m}, p̄: Ω(J) → ω_m and f < ω_m, V_t(β, J, p̄, f) is the set of
  k < ω_{m−1} for which some r ≤ q and v satisfy:
  - y <_m v ≤ γ_r;
  - min C^{(i)}_{h_v(i)} > g(i) on I_m;
  - r ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧ Ṗ_v↾Ω(J) = p̄.

  This is [G] 8.26's V_t, read with 3G's fold and pattern. The maps are ⊑_m-monotone, since <_m is a tree order
  (LIT-ρ (b)). There are ℵ_m of them per β: GCH in W_η, and ℵ_m is regular because m is a successor.
- *The fusion.* It is [FR2] D.4 (iii), that is, [FR] §5 with [T] 10.4 / 10.8's replacements. It is run with:
  - the staircase of 3H.4;
  - the pattern tasks of 3H.4 (d);
  - every task at a limit stage and null attaches at the successors (§3F's fix, with ξ ↦ ω_n + ω·ξ in B_n);
  - the top's tags chosen last by (IK^κ) in 3G.2's windowed form.

**Lemma 3H.1 (the count: 3G's design satisfies EHFULL 2F.3″) [PROVED from 3G.2, 3G.3′, 3G.3 (b), (D1), LIT-ρ, and
Theorem 3G.4; the counting step is [EH] Lemma 2F.3 (Referee 6)].** Fix m ∈ I and a vertex v.
- (a) *Every step type is injective, across all blocks.*
  - The position step ζ ↦ π_b(ρ̄(ξ^{v,b}_ζ, v)) is injective within a block, because ζ ↦ ξ^{v,b}_ζ, ρ̄(·, v) and π_b
    are injective.
  - Distinct blocks have disjoint π-ranges, by (D1) of the design (st^I, π↾) (3G.3 (a)).
  - The first-coordinate branches are ψ_v, which is injective, and, for fixed (n, ε), c ↦ K_v(c) = ht_{m_n+ε}(c),
    which is injective on pred_{m_n+ε}(v) (subadditivity: pred_j(c) = pred_j(v) ∩ c there).
  - There is no jump step. 3E.8C's κ̂-jump, whose position map is not injective ([EH] 2F.3″'s "which designs"), does
    not occur in Φ^W.
- (b) *Records.* An address is (endpoint, length), (n, ε, K, (endpoint, 0)) or (ψ, address). So the record set F_m
  is countable, and (S1), (S2) of [EH] 2F.3 hold with ℵ_0 in place of ℵ_{m−1}.
- (c) *(S0) in [COF]'s indexing.* EHFULL's warning ("(S0) fails in [COF]'s indexing") concerns the zone
  P_{<m} ∪ (P_m ∩ [0, ht_{m−1}(v)]) of [F]'s indexing, read in [COF]'s. 3G.3′ shifts the zone down by one block:
  Z(v) = P_pre ∪ P_{<m−1} ∪ (P_{m−1} ∩ [0, h′_v(m − 1)]).
  - This gives |Z(v)| ≤ ℵ_{s_0+1} + |m|·ℵ_{m−1} + ℵ_{m−1} = ℵ_{m−1} (m − 1 ≥ s_0 + 1 by 3G.2; h′_v(m − 1) < ω_m by
    LIT-ρ (a), since X_{m−1}(v) ⊆ pred_{m−1}(v)).
  - The two E-blocks P_m (F^m) and P_{m−1} above the height (σ^m) are E-typed or dead, not Z-typed.
  - This is [F]'s zone in [COF]'s indexing: [F]'s P_j is [COF]'s P_{j−1}.
- (d) *Where the chains end.* By 3G.3 (b), every position chain from a block ≥ m + 1 that does not stop above a
  height passes through P_{m+1} and ends in P_m. So Z-type endpoints arise only from positions inside Z(v) itself
  (length 0), from the K-branch of first coordinates with m_n + ε ≤ m − 2, and from ψ-addresses (ψ, (q, 0)) with
  ψ_v c ∈ Z(v).
  - In particular, a node is never sent into Z from the blocks above m + 1.
  - Node 0 lies in no X_b(v), since ρ(0, v) = 0 < ω_{st^I(b)} ([EH] 2F.3′ (d) notes ρ(0, ·) = 0). So 2F.3′ (d)'s
    mechanism, node 0 read in every block and jumping into Z, has no analogue here.
  - (The count does not depend on (d): by (a), each (endpoint, length) names at most one position, whatever the
    number of blocks.)
- (e) *The x/α clause.* [EH] 2F.3″ asks for the analogue of [RE] 3E.8D (c): equal addresses for x and α. This is
  Clean^W, both clauses (positions and first coordinates), as in 3E.8D (c), which covers both. Theorem 3G.4 proves
  it for every arm of 3H.5 (referee H).
- So [EH] Lemma 2F.3 applies at every m ∈ I:
  - fold_m(v) has ≤ ℵ_m values;
  - each slot P_v(t), P_v(s, t) has ≤ ℵ_{m−1} entries, with ω_1 values, and is coded injectively into ω_m
    ([EH] 2F.3: each of t's ≤ 2 endpoints has ≤ ℵ_{m−1} addresses by (S2), so there are ≤ ℵ_m^{ℵ_{m−1}} = ℵ_m
    contents; OPP12 nit R1: an earlier wording said "countably many entries", which confused the record set F_m,
    countable by (b), with the entries, whose number is bounded by (S2));
  - P_v: D_β ∪ D_β² → ω_m is an (M^{≤2})-assignment at ℵ_m, and its Ω(D_β)-form is covered by (M^{<ω}) ([EH] 2A.1,
    2F.1 (b)).

  This is 3G.5 (a)'s count, now with the source of the counting step. ∎

*Answer to the port note.* Yes, the 3G design avoids the count failure. The failure needs a non-injective step: a
node of level ≤ m read in many blocks and sent to one coordinate. Φ^W has no such step. Low-level nodes are not read in
any block ≥ m + 1 (3G.3 (b)), and first coordinates reach Z only through the injective K-branch. EHFULL's HOPE for
fixed points, "a design with injective step types, (S0) in [F]'s zone and the 3E.8D (c) analogue", is realised by
3G.2–3G.4 at cofinality ω.

### The level-m inputs at ordinal levels

**Lemma 3H.2 (the stabilisation inputs at m ∈ I) [PROVED modulo the cited results].** Let m ∈ I. Then m and m − 1
are successors in J, ℵ_{m−1} and ℵ_m are regular, and ω_m < η.
- (a) *(In1): Lemma 8.8 at level m − 1.* Let t_0 = (q_0, y_0, g_0) with y_0 = γ_{q_0}, and let ⟨F_ε : ε < ω_m⟩ be
  ⊑_m-monotone maps into P(ω_{m−1}). Then some t* ⊑_m t_0 with ρ(y_0, y*) = 0 and y* = γ_{q*} is stable for every
  F_ε.
  - This is [G] Lemma 8.8 (Referee 4) at level m − 1, with §3F.3's lifting g(m) := 0 (referee G). I_m ⊆ I_{m−1}
    also at η.
  - [FR2] D.4 uses Lemma 8.8 at every level n ∈ J. It needs only [COF] 5.4's continuous limits below the regular
    ω_{n+1}, attach, and ladders of order type ω_{n+1} < η, which [COF] 13.17 lists as valid at every level
    (referee F2).
  - 8.8 uses only the < λ-closure of the R-factor, which R^{η,τ} has ([FR2] X.1 (a); [EH] 2F.1 (d)).
- (b) *(In2): [ADG] Lemma 13.1 at level m, with P = P^η.* The proof is verbatim. It uses:
  - the walk formula;
  - LIT-ρ (b);
  - [S] Claim 4.0 (ii);
  - the definition of the □_η-forcing;
  - the < λ-closure of R.

  None of these depends on m < ω or on η = ℵ_ω. The ℵ_ω-specific phrases read as follows:
  - "otp(E_θ) ≤ ω_m ≤ ℵ_ω" becomes otp(E_θ) ≤ ω_m < η. The □_η-forcing allows ladders of order type ≤ η ([COF] 6.5;
    [FR2] D.4's diagonal ladder of type η).
  - "b_θ < λ" holds with λ = η⁺.
  - The R-part is a union of < ℵ_{m+1} < λ conditions.
  - In (iv), g_θ(i) = sup_ξ g_ξ(i) < ω_{i+1} for i ∈ I_{m−1} = J ∩ [m, η). The reason: θ < ω_{m+1} ≤ ω_{i+1}, and
    ω_{i+1} is regular since i + 1 is a successor.
  - The ρ-bound (ii) is computed from tp(E_θ ∩ b_ξ) = otp(D_θ ∩ ξ) < ω_m and the finite tail terms, each < ω_m by
    hypothesis (b). This holds at every ordinal m.
- (c) *[ADG] Lemma 13.2 at ordinal levels.* □_{ℵ_m} holds in W_η, V* and W_η⁺ for every ordinal m ≥ 1. (Only W_η
  is used, in 3H.4 (a).)
  - Jensen's theorem gives □_κ in L⁻ for every uncountable cardinal κ of L⁻.
  - 𝔻4 keeps the cardinals and cofinalities of L⁻ ([T] 2.4; [H] 3.4). So ω_m and ω_{m+1} are the same in every
    intermediate model. V* is not an intermediate model of the P^η-slot 𝔻4, but it has the cardinals of W_η,
    since P^η × R^{η,τ} is (η + 1)-strategically closed of size λ (referee I).
  - The three clauses of a □-sequence are absolute.
  - 13.2's proof never uses m < ω.
- (d) *(M1)–(M4) at ℵ_m.* [EH] 2F.1–2F.2 (Referee 6: CORRECT) give, at every successor cardinal θ < η:
  - (M1) (Prop 1.3: |J_{βθ}| < ℵ_m on H_m-edges);
  - (M2) in its club, set-valued and (M^{<ω}) forms (Thm 2.5, Cor 2.6, Thm 2A.1, with [OPP7] Lemma 7.2);
  - (M3) (the ground ω-colourings);
  - (M4) (pull-back maps, at ordinal levels and for window designs).

  These hold in W_η, in V* (the slot P^η × R^{η,τ}) and in W_η⁺, at fixed points included.
- (e) *Counts.* |D_β| = |β × ω_m| ≤ ℵ_m and |Ω(J)| < ℵ_m for |J| < ℵ_m. So, by GCH and the regularity of ℵ_m, there
  are ℵ_m choices of J, of p̄ and of f, as in [G] 8.26. ∎

**Lemma 3H.3 ([G] 8.24C at η) [PROVED modulo [FR2] D.4 (referee F2), Lemma 3H.2 (d) and 3G.3 (c)].** [FR2] D.4's
F.4 holds at η for the (M)-π-rows of 3G.2 at every m ∈ I, with G^{(m)} replaced by H_m↾C_m.
- *Proof.* G^{(m)} enters [FR] §§3–5 in exactly the four places that [G] 8.24C lists:
  - the ground ω-colourings: use (M3);
  - χ(G^{(m)}↾D) > ℵ_m on clubs ([FR] Lemma F.2, which [FR2] D.4 checks at m ∈ J*): use (Club-χ)(H_m) from (M2);
  - the windows: use 3G.3 (c) in place of [FR2] D.3 (b);
  - the adjacency in the targets: use T^I.

  All four inputs hold at ℵ_m by 3H.2 (d). The heights, stable classes, tasks and levels of arms concern only
  P-data and β as an ordinal ([FR] 5.5), and [FR2] D.4 has checked them at η. ∎
- In the 8.26.1 convention, only the fourth place and the fusion's frame are used. θ*_m is chosen by 8.26B (3H.4
  (b)), not by [FR]'s chromatic choice.

### The staircase with diagonal systems, and the capture

**Construction 3H.4 (the port of [G] 8.26A, 8.26B and 8.26D) [PROVED modulo Lemma 3H.2, Lemma 3H.3, [FR2] D.4 and
§3F at η (3G.6)].** Work in W_η, for given names (k̇, u̇) and below a given p_0.
- (a) *The diagonal system at m ∈ I (8.26A).* Start from the level-m triple s_0 = (q, b_0, g) produced by the
  staircase's Lemma 8.8 step (c). Fix □_{ℵ_m}-ladders ⟨S_θ : θ < ω_{m+1} limit⟩ with 0 ∈ S_θ (3H.2 (c)). Build
  ⟨s_θ, t_θ : θ < ω_{m+1}⟩ exactly as in 8.26A:
  - t_θ is the (In1)-triple (3H.2 (a)) for the ℵ_m maps V(θ, J, p̄, f), J ∈ [D_θ]^{<ℵ_m};
  - s_{θ+1} is an attach above t_θ that keeps g;
  - at limit θ, s_θ is [ADG] 13.1's bound (3H.2 (b)).

  8.26A's claims (a)–(c) hold with the same proofs:
  - (a) ⊑_m-decreasing;
  - (b) ρ(b_0, y_{t_θ}) = 0;
  - (c) heredity: t_θ is stable for every V(β, J, p̄, f) with β ∈ C_m ∩ (θ + 1).

  Each proof uses only (In1), 13.1 (i)–(iv), LIT-ρ (b) and the heredity of stability, all read at level m.
- (b) *The diagonal choice at m ∈ I (8.26B).* 𝒜(θ) := {((k, f), p) : p ∈ Pat(θ), f < ω_m, k ∈ V_{t_θ}(θ, p, f)}
  lies in W_η, and its labels (k, f) are coded below ω_m.
  - (M2)'s set-valued choice on C_m ∩ Lim (3H.2 (d)) gives a limit θ*_m ∈ C_m with the following property. For each
    ((k, f), p) ∈ 𝒜(θ*_m) there is β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m such that k ∈ V_{t_{θ*_m}}(β, J_{βθ*_m},
    p↾Ω(J_{βθ*_m}), f), and t_{θ*_m} is stable for this map.
  - The proof is 8.26B's. |J_{βθ*_m}| < ℵ_m by (M1), so the map is one of those stabilised at step β, and (a) (c)
    carries the value down to t_{θ*_m}.
  - Put t*_m = (q*_m, y*_m, g*_m) := t_{θ*_m}.
- (c) *The staircase over J.* The levels n ∈ J are treated in increasing order, as in [FR2] D.4 ([COF] 13.17's
  staircase, with Lemma 8.8 in place of 6.3). J has order type η.
  - *Start of level n.*
    - n = j_0: the base.
    - n a successor: an attach above t*_{n−1} with ρ = 0.
    - n a limit: [COF] 6.4's limit rule. y_n = sup_{n′<n} y*_{n′}, the ladder is {y*_{n′} : n′ < n} ∪
      {y_{λ′} : λ′ < n limit}, and the R-parts are united (< λ of them).
  - *Level n.* Lemma 8.8 at level n for [FR]'s own maps (V^n for n ∈ J*, U_n otherwise), as D.4 does. Then:
    - if n ∈ I, the system (a) and the choice (b) below 8.8's triple, with t*_n := t_{θ*_n};
    - if n ∉ I, t*_n := 8.8's triple.
  - *Links.* Every consecutive link inside a level and into a successor level is 0 (the values ρ(y*_{n′}, y_λ) into
    a limit start are not 0, and they are not needed):
    - ρ(y*_n, start of level n + 1) = 0, by the attach;
    - start of level n → 8.8's node: 0, by 8.8 (E), at successor and limit levels alike;
    - 8.8's node → y*_n: 0, by (a) (b), at n ∈ I.
  - *(St) at η [PROVED].* Let α_0 = sup_n y*_n be the staircase's top. Its ladder is [COF] 6.4's limit rule at
    λ = sup J: C_{α_0} = {y*_n : n ∈ J} ∪ {y_λ : λ ∈ J limit}, so y*_m ∈ C_{α_0}. Then ρ(y*_m, α_0) < ω_m.
    - By the walk formula, ρ(y*_m, α_0) is the maximum of three terms:
      - otp(C_{α_0} ∩ y*_m), which is < ω_m, because C_{α_0} ∩ y*_m ⊆ {y*_n : n < m} ∪ {y_λ : λ < m limit} has
        cardinality ≤ |m| < ℵ_m;
      - ρ(y*_m, y*_m) = 0;
      - the tail terms ρ(ξ, y*_m), for ξ between the last limit point y_{λ_0} ≤ y*_m of the ladder and y*_m. Each
        is 0 by the links and LIT-ρ (b).
    - So 3F.1 (a) holds with < ω_m in place of < ω. 3F.1 (b) and (c) need only < ω_m, and they hold verbatim:
      ρ(y*_m, w_ν) < ω_m for every limit stage ν, and ρ(y*_m, α) < ω_m.
    - This removes 3G.6's qualifier "modulo zero links at limit levels". That qualifier is 8.8 (E) at limit
      levels, which [FR2] D.4 uses.
  - t*_m ⊑_m (8.8's triple at level m), so t*_m is still stable for [FR]'s own level-m maps.
  - All of the staircase, including ⟨t*_m, θ*_m : m ∈ I⟩, is put into x ∈ M′_0, with I and the enumerations of (d).
- (d) *Pattern tasks and bookkeeping.* For m ∈ I the pattern tasks are (2, m, k, f, β, ȷ̄) with:
  - β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m;
  - ȷ̄ < ω_m the index of a pattern p̄ on Ω(J_{βθ*_m}) in a ◁-least enumeration in x;
  - f < ω_m;
  - k ∈ V_{t*_m}(β, J_{βθ*_m}, p̄, f).

  There are ℵ_m of them. Their entries are ordinals < ω_{m+1}, so they lie in M′^{(m+1)}. [FR2] D.4's bookkeeping
  ([F] 9.6's, at every n ∈ J) with §3F's fix gives each of them to ℵ_{m+1} limit stages of B_m.
- (e) *The capture at a limit stage ν ∈ B_m with task (2, m, k, f, β, ȷ̄).* It is 8.26D's, which is 3F.2's
  steps (1)–(6) at η (3G.6's row "(In3) at limit stages").
  - Let A be the set of h_v↾I_m for which some r ≤ p_ν and v with w_ν <_m v ≤ γ_r force k̇(v) = k ∧ π_m(v) = β ∧
    fold_m(v) = f ∧ Ṗ_v↾Ω(J) = p̄, with J = J_{βθ*_m}.
  - *A is large-min-C cofinal on I_m.* Raise ([T] 10.3 / 10.7; ρ = 0, heights above a given h on J) gives q ≤ p_ν
    and z′. Then (q, z′, max(g*_m, h)) ⊑_m t*_m, since ρ(y*_m, z′) ≤ max(ρ(y*_m, w_ν), 0) < ω_m by (c).
  - Stability of t*_m for V(β, J, p̄, f) gives a witness v with z′ <_m v. So w_ν <_m v, and h_v > h on I_m
    ([F] 4.1 (ii)).
  - A ∈ M′^{(m+1)}, as in 3F.2 (4). SCP (e) at level m ([T] 10.3 / 10.7 = [FR2] D.4's (G2)) gives the ◁-least capture
    x_ν ∈ M′^{(m+1)} with w_ν <_m x_ν. This is followed by the domain step (so x_ν ∈ dom p^R_{ν+1}) and an attach with
    ρ = 0.
- (f) *The top.* The fusion's lower bound r has top α, with ladder C_α = {w_ν : ν < η} of type η. π_m(α) = θ*_m for
  every m ∈ I, and the top's tags are chosen last by (IK^κ). These are [FR2] D.4's "domain step, R-unions and the top
  with π(α) = θ*", and 3G.2's top rule.
- The staircase is built level by level at the set-up, so no level needs to be known in advance ([G] 8.26.1D (1);
  Referee 11's point). ∎

**Definition 3H.5′ ((Cap^{sel}) at η; [G] 8.26.1A with I and T^I).** (Cap^{sel}) at η says the following. For every
assignment (k̇, u̇) and every p_0, the fusion of 3H.4 can be run below p_0 so that the following holds. Let r′ ≤ r
decide κ = k̇(α), f* = fold_m(α) and p* = P^m_α, with m = m(κ) ∈ I. Then for some β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m there
is an arm x = x_ν at a limit stage ν ∈ Ar ∩ B_m such that r′ forces:
- w_ν <_m x;
- k̇(x) = κ, π_m(x) = β and fold_m(x) = f*;
- P_x = p* on Ω(J_{βθ*_m});
- lev(x, α) = m + 1, {x, α} ∈ H and x ∈ T^I_α.

**Proposition 3H.5 ((Cap^{sel}) holds at every cf-ω fixed point) [PROVED modulo Construction 3H.4 and its inputs].**
*Proof.* This is 8.26D's verification at η.
- r′ exists: P^η × R^{η,τ} adds no new sequences of length ≤ η. P^η is (η + 1)-strategically closed ([T] 2.2;
  [FR2] D.5 (b)), and R^{η,τ} is < λ-closed; the product's profile is [OPP11] Lemma 11.3. So fold_m(α) < ω_m and the pattern P^m_α, a function on Ω(D_{θ*_m}) of
  size ℵ_m, are decided by some r′ ≤ r.
- (r′, α) witnesses κ ∈ V_{t*_m}(θ*_m, p*, f*):
  - r′ ≤ r ≤ q*_m;
  - y*_m <_m α, by 3H.4 (c) (3F.1 (c));
  - the thresholds on I_m, by [FR] 5.5's ĝ, chosen after the staircase (3F.2 (7));
  - π_m(α) = θ*_m, by 3H.4 (f);
  - κ < ω_{m−1}, by the choice of m(κ).
- So ((κ, f*), p*) ∈ 𝒜(θ*_m). 3H.4 (b) gives β and a pattern task (2, m, κ, f*, β, ȷ̄) with
  p̄ = p*↾Ω(J_{βθ*_m}), and that task ran at a limit stage ν ∈ B_m (3H.4 (d)). By (e) and (f), its arm x_ν satisfies
  the following:
  - w_ν <_m x_ν;
  - r′ forces k̇(x_ν) = κ, π_m(x_ν) = β, fold_m(x_ν) = f* and Ṗ_{x_ν}↾Ω(J_{βθ*_m}) = p̄, since r′ ≤ r ≤ the
    capturing condition;
  - lev(x_ν, α) = m + 1. Indeed ρ(x_ν, α) ≥ ν + 1 > ω_m ([COF] 6.5 (d)), and ρ(x_ν, α) ≤ max(0, ρ(w_{ν+1}, α)) <
    ω_{m+1} (3F.2 (8));
  - {x_ν, α} ∈ H, by h_{x_ν}↾I_m ∈ A ([FR] 5.5's edges; [FR2] D.4's verification);
  - x_ν ∈ T^I_α, by 3G.2's definition of T^I: β, θ*_m ∈ C_m are H_m-adjacent, {x_ν, α} ∈ H, and m ∈ I;
  - ν ∈ Ar, because x_ν ∈ dom p^R_{ν+1} ([RE] 3E.11B (b); 3G.6). ∎

### The Row win and LH^0

**Theorem 3H.6 (Row wins 𝔊^{T,W}_η at every fixed point of cofinality ω) [PROVED modulo the inputs of 3H.8].** Let
η be a fixed point with cf η = ω, in 𝔻4 over L⁻. In V* = W_η[P^η × R^{η,τ}], every assignment has a targeted match
against (z^W, T^I, 𝒲). So Row wins 𝔊^{T,W}_η with these fixed moves.

*Proof.* This is [G] 8.26.1D's proof, steps (1)–(7), with the following replacements. Row's moves are fixed, so it
suffices to find, below any p_0, a condition forcing a targeted match for given names (k̇, u̇).
- (1) *Fusion.* Run 3H.4 below p_0, for all m ∈ I at once. Let r be its lower bound, with top α.
- (2) *The top's data.* Take r′ ≤ r deciding κ, and then f* and p* for m = m(κ) ∈ I (3H.5's first bullet).
- (3) *The arm.* Proposition 3H.5 gives β and x = x_ν as in 3H.5′.
- (4) *Cleanness.* Theorem 3G.4 applies: m ∈ I, ν ∈ Ar ∩ B_m is a limit, w_ν <_m x, (x, α) ∈ T^I and
  lev(x, α) = m + 1. Also w_ν ⊴ α and w_ν < x < w_{ν+1} ([COF] 6.5 (ii)), which 3G.1's setting requires. Its other inputs are [FR] 5.4's invariant dom p^R_ν ⊆ w_ν (kept by [FR2] D.4) and (IK^κ) in
  3G.2's form (3H.4 (f)). So r ⊩ Clean^W(x, α), and so does r′.
- (5) *Pull-back.* Apply [G] 8.24G in 3G.5 (a)'s form (rows Φ^W, addresses 3G.3′, Clean^W, 3E.8E's typing).
  - The hypotheses are (x, α) ∈ T^I of level m + 1, fold_m(x) = fold_m(α) = f*, Clean^W(x, α), and P_x = P_α on
    J ∪ J² ⊆ Ω(J), with J = J_{βθ*_m} read through D_β. All of these hold under r′.
  - So r′ ⊩ u_x↾J^W_{xα} = u_α↾J^W_{xα}.
  - The counts behind the pattern are Lemma 3H.1. Nothing in 8.24G reads the ℓ-label, a full pattern or the
    star-level convention ([G] 8.26.1D (5); [F16] G4).
- (6) *The match.* k̇(x) = κ = k̇(α).
  - The window is J^W_{xα} ⊆ J_{xα}, and |J_{xα}| ≤ ℵ_m < η by 3G.3 (c).
  - The commitments are 3G.3 (e) (README Prop 8.8 / Cor 8.9 for the design (st^I, π)).
  - So r′ forces that (x, α) is a targeted match.
- (7) *Density.* The set of such r′ is dense below p_0.
- V* ⊨ ZFC + GCH: the forcing is (η + 1)-strategically closed × < λ-closed, of size λ. ∎

**Corollary 3H.7 (LH^0 at cf-ω fixed points) [PROVED modulo Theorem 3H.6, README Lemma 2.8, [G] Lemma 2.1, README
§3.3's λ-strategic closure of S = C(λ) ∗ A(λ) over W_η[X_λ], [T] 2.2's profile of X_λ, and (for the second slot)
[OPP10] Lemma 10.2A (round 16: HOLDS)].** Let η be a fixed point with cf η = ω, and let W_η⁺ = W_η[G_X][G_S] be
README's model (Def 3.3) for either fixed-point slot of [T] 2.2. Then Opponent has no winning strategy in 𝔊^{T,W}_η in
W_η⁺. That is, LH^0(η) holds (README §9.1).
- *Slot X_λ = P^η ([T] 2.2, first bullet).* This is README Prop 7.10 (b′)'s argument for 𝔊^{T,W}.
  - Let G_R be R^{η,τ}-generic over W_η⁺. R^{η,τ} ∈ W_η is the same poset there, and it is still < λ-closed:
    P^η adds no η-sequences, and S adds no < λ-sequences.
  - So G_S is S-generic over W_η[G_P][G_R] = V*, and S is still λ-strategically closed in V*, since partial plays of
    length < λ lie in W_η[G_P].
  - Row wins in V* (Theorem 3H.6), hence in V*[G_S] = W_η⁺[G_R] (README Lemma 2.8).
  - An Opponent winning strategy σ ∈ W_η⁺ would still win in W_η⁺[G_R] ([G] Lemma 2.1, since R^{η,τ} adds no
    < λ-sequences over W_η⁺). This is a contradiction.
- *Slot X_λ = P^η × R^η ([T] 2.2's 15:40 rule).* Here R^η = R^η_{J*}, with J* = [FR2] D.0's J*, the index set of
  R^{η,τ}. [T] 2.2's rule allows any J* ⊆ J, but the splitting needs the two index sets to be equal (referee I).
  This is [OPP10] Proposition 10.2's proof, read at η.
  - Lemma 10.2A is profile-only. T's conditions have domain in [λ]^{≤η}, and its entries are τ′_v: v → ω and τ_v on
    ⋃_b {b} × ω_{b+1}. These are 2^η = λ entries, so T is < λ-closed of size λ^η = λ (GCH).
  - P^η × R^η is (η + 1)-strategically closed ([T] 2.2), which is 10.2 (1)'s input.
  - Steps (2)–(6) are verbatim, with Theorem 3H.6 in place of Theorem 9.11.
- *Consumer.* README Theorem 7.11 (at every cofinality, modulo [G5] §§4–7 and [COF] 2.1, 2.3) turns LH^0(η) into a
  killer of η⁺ after P_Λ^η, and Lemma 2.7 keeps it (Remark 9.2′). ∎

### Inputs, scope and what is left

**3H.8 Inputs, with their referee records.**
- *The port (this section):* Lemmas 3H.1–3H.3, Construction 3H.4, Proposition 3H.5, Theorem 3H.6 and Corollary 3H.7
  (referee I).
- *The ℵ_ω originals:* [G] 8.26A, 8.26B, 8.26D (Referee 14); [G] 8.26.1D (Referee 15).
- *(In1):* [G] Lemma 8.8 (Referee 4); §3F.3 (referee G); [FR2] D.4's use of 8.8 at every level (referee F2).
- *(In2):* [ADG] 13.1–13.2 (referee P3-1), modulo Jensen's □ in L and [H] 3.4.
- *(In3), (St) and the bookkeeping:* §3F (referee G).
- *(M1)–(M4):* [EH] 2F.1–2F.2 (Referee 6), over [EH] 1.3, 2.5, 2.6, 2A.1, 2B.1 (their referees) and [OPP7] 7.2.
- *The fixed-point fusion:* [FR2] D.4 (iii) and D.5 (b) (referee F2), over [T] 10.3 / 10.7 (SCP, Raise) and
  [COF] 6.5, 13.17.
- *Rows, kill and pull-back:* §3G (referee H), over [G] 8.24A–B, 8.24E–G, 8.25G, [RE] 3E.8, 3E.11A–B (referees 4, 11,
  14, D, F).
- *Transfer:* README Lemma 2.8 and Prop 7.10 (b′) (F-R1); [G] Lemma 2.1; [OPP10] 10.2A, 10.2 (round 16).
- *Also used:* [COF] 6.4 (the limit rule in (St)) and 6.5; LIT-ρ; [T] 2.2 and [FR2] D.5 (b) (the (η + 1)-strategic
  closure, for 3H.5's decision and GCH in V*); README Lemma 3.4 and Theorem 7.11 (the consumer).

**3H.9 3G.6's open rows, closed.**

| 3G.6 row | Status now | Where |
|---|---|---|
| (St) "modulo zero links at limit levels" | PROVED: the link at a limit level is 8.8 (E) | 3H.4 (c) |
| (In2) ([ADG] §13) "not re-checked" | PROVED at every ordinal level m with ℵ_m regular | 3H.2 (b), (c) |
| [G] 8.26 "not re-checked" | Ported: PROVED modulo its inputs | 3H.4, 3H.5 |
| [EH] (M1)–(M4) at ℵ_m "SKETCH (scope)" | PROVED modulo 2F.1's inputs read at θ ([EH] 2F.1–2F.2, Referee 6) | 3H.2 (d) |
| [G] 8.24C, 8.25A–B "SKETCH (scope)" | 8.24C PROVED at η; 8.25A–B not used | 3H.3; [G] 8.26.1D's "not used" list |
| 8.24F's count (the port note) | PROVED: 3G's design is an instance of [EH] 2F.3″ | 3H.1 |

**What is left for LH^0 at every singular η.**
- ℵ_ω: [G] 8.26.1D with [OPP10] 10.2.
- Fixed points of cofinality ω: here (3H.6–3H.7).
- Non-fixed ℵ_δ ≠ ℵ_ω: p1175port. 3H.1's injective design and 3G.8 (ii)'s I-tag are candidates for the first
  coordinates. I have not checked them there.
- Fixed points of uncountable cofinality: 3G.7's Residues 1 and 2 are OPEN. The diagonal system and the capture
  (3H.2–3H.4) are level-local and would transfer to the intervals of the hybrid design, but the kill does not.
- So README Remark 9.2′'s hypothesis "LH^0 at every singular" is still open in general.

## 3I. One theorem for cofinality ω

*Coordinator request of about 19:55. This section states one theorem for all singulars of cofinality ω, checks
that its three proofs fit one 𝔻4, and states the truncation at ℵ_{ω_1}. Sources:
- [G] = GUESS §9 (Theorem 9.11 = 8.26.1D, 9.12B, 9.13, 9.14);
- [PO] = PORT.md §§0–3A (Theorem P.9, Corollary P.9A, STATUS of 19:49);
- §3H of this file;
- [T] = ../../p1175h/notes/TOWER.md 2.2;
- README = ../../p1175h/README.md (Def 3.3, §3.3, Lemmas 2.7–2.8, Prop 7.10 (b′), §9.1, Thm 7.11);
- [OPP10] 10.2A, 10.2;
- [BD] = BOUND.md (Theorem B, B.3, B.6–B.9), read only.

Cofinality > ω is not treated: FABLE17's "based arms" are not used until they are refereed.*

### 3I.0 Results

- **Theorem 3I.1 (cofinality ω).** Work in README's 𝔻4 over L⁻, with [T] 2.2's slots. For every singular η of
  cofinality ω, Row wins 𝔊^{T,W}_η with fixed moves in W_η[P^η × R^{η,τ}], LH^0(η) holds in README's W_η⁺, and η⁺ has
  a killer.
  - The label is PROVED modulo the inputs of the three chains (3I.6).
  - At η = ℵ_ω and at the fixed points, (a) and (b) rest on PROVED and refereed inputs, and on Lemma 3I.3 (referee
    J) when the slot's index set differs from the chain's. (c) is also modulo README Theorem 7.11 ([G5] §§4–7).
  - At the non-fixed η ≠ ℵ_ω, the inputs include [PO]'s scope items S2–S4. They were SKETCH at [PO] STATUS 19:49.
    Since then S2 is [PO] §Q (Q.1–Q.2; its referee was launched at 20:02), and S3, S4 are [G] §10 (10.2B–10.6B, not
    yet refereed). [PO] P.2's zero links are [G] 10.5 (a).
- **One design (3I.2): no conflict.** 𝔻4 contains none of the rows, tags, windows or star sets.
  - Each chain's fixed moves live in its own side model V*_η, and LH^0(η) mentions none of them.
  - So the raised window starts (3G.2) and [PO]'s routing tags and coarse level K = {j_0} ∪ I_c need not coexist:
    they are Row's moves at disjoint classes of η, chosen after 𝔻4.
  - What 𝔻4 must fix uniformly is the slot X_{η⁺} at each singular η, and all three chains use README's slots.
  - The one imprecision is the index set of the slot's R^η. [T] 2.2 says "J* from ν's base", and the base is not
    canonical ([T] §4: "any base j_0"). Lemma 3I.3 shows that closing (A) works for any two index sets.
- **Lemma 3I.3 (closing (A) is insensitive to the index sets) [PROVED].** It covers [OPP10] 10.2, [PO] P.9A, and
  both slots of 3H.7 in one statement. 3H.7's remark that the splitting needs equal index sets is no longer needed.
- **S2, S3 at non-fixed η (3I.4).** 3H.2 (b)–(c) and 3H.4 (a)–(b) nowhere use that η is a fixed point, except for
  the counts (3H.1, to be replaced by [PO] P.1 (c)). So they are offered for S2 ([ADG] §13 at infinite m) and for the
  8.26A–B part of S3, as a cross-check of [PO] §Q and [G] §10, which supersede them. That reading is mine and is
  labelled SKETCH. S4 and 8.25B's pattern tasks are not touched here.
- **The truncation 𝔻4↾ℵ_{ω_1} (3I.5).** Fixed points play no role there. The statement "no cardinal ≤ ℵ_{ω_1} is a
  witness for ℵ_1" is not yet proved. It is PROVED modulo (T1)–(T5) of 3I.5. Unwritten are:
  - the transfer of the chains to the truncation: for [PO]'s chain a [BD] B.9-type check, and for [G] 9.11 a re-run
    of [BD] B.4 (W_{ℵ_ω} now follows the longer 𝒬 up to ℵ_{ω_1});
  - a closing at every ℵ_{δ+1} with ω < δ < ω_1 ([BD] B.6–B.7 are written at ℵ_{ω+1} only);
  - [BD] B.1–B.3 at the bound ℵ_{ω_1} (routine).

### The theorem

**Theorem 3I.1 (Row wins, and LH^0, at every singular of cofinality ω) [PROVED modulo 3I.6].** Let 𝔻4 be README's
class forcing over L⁻ (Def 3.3). Its slots are those of [T] 2.2:
- X_{η⁺} = P^η × R^η_{J_η} at every non-fixed singular η;
- X_{η⁺} = P^η at every fixed point, or P^η × R^η_{J_η} there too (the 15:40 variant 𝔻4^R).

Here J_η is any set of successor levels of η. README §3.3 says "J* from ν's base", §2.4 allows any base, and the
value [2, ω) at ℵ_ω (j_0 = 1) is README §14's. Let η be singular with cf η = ω,
and λ = η⁺. Then:
- (a) Row wins 𝔊^{T,W}_η with fixed moves in V*_η = W_η[P^η × R^{η,τ}]. Here R^{η,τ} is the side forcing of the
  chain that handles η, with its own index set J*.
- (b) LH^0(η): Opponent has no winning strategy in 𝔊^{T,W}_η in README's W_η⁺.
- (c) README Theorem 7.11 turns (b) into a killer of η⁺ after P_Λ^η. It survives to the final model (README Lemma
  2.7, with [LIT-CF] for the class tail).

*Proof.* Write η = ℵ_δ. Since η is singular, δ is a limit and cf δ = cf η = ω. The three cases below are exhaustive
and disjoint.
- *δ = ω.* (a) is [G] Theorem 9.11 (= 8.26.1D). (b) is [G] 9.12B (= [OPP10] 10.2).
- *ω < δ < η (non-fixed).* (a) is [PO] Theorem P.9. (b) is [PO] Corollary P.9A.
- *δ = η (fixed).* (a) is Theorem 3H.6. (b) is Corollary 3H.7.

(b) in general is Lemma 3I.3 applied to (a), with J_1 = J_η (J_1 = ∅ for the slot P^η) and J_2 the chain's J*. When
J_1 = J_2 it is [G] 9.12B, [PO] P.9A or 3H.7, as cited. (c) is README Remark 9.2′ at η, modulo README Theorem 7.11. ∎

### One design? The compatibility checks

**3I.2 The compatibility table.**

| Item | ℵ_ω ([G] §9) | non-fixed η ≠ ℵ_ω ([PO]) | fixed η (§3H) | Conflict? |
|---|---|---|---|---|
| The forcing | 𝔻4 over L⁻; W_η is the model before X_{η⁺} | same ([PO] §1) | same (3H conventions) | none |
| Slot X_{η⁺} | P^η × R^η_{[2,ω)} (README §3.3) | P^η × R^η_{J_η} ([T] 2.2, "ν's base") | P^η ([T] 2.2), or P^η × R^η_{J_η} (15:40 rule) | wording: J_η is not canonical; harmless by Lemma 3I.3 |
| Side model V*_η | R^{η,τ} over [2, ω), τ on [F]-indexed blocks j ≥ 2 | R^{η,τ} over the successors in (j_0, δ), τ on ⋃_{b∈J} {b} × ω_{b+1} | R^{η,τ} over [FR2] D.0's J*, τ on ⋃_b {b} × ω_{b+1} | none: side forcings, not in 𝔻4 |
| Rows | Φ^fin = Φ^{κτ}: κ̂-rows with an ω-valued level tag | Φ^{ρK}: [FR] F.1's full blocks, routing tags P.3, coarse level K = {j_0} ∪ I_c | Φ^W: window design (st^I, π↾) with raised starts, I-tag | none: Row's moves, defined in V*_η from W_η-parameters, one recipe per class of η |
| Star sets | I_c = [3, ω) | I_c ⊆ J*, of order type ω, with (I1) | I ⊆ J*, of order type ω, m_{n+1} ≥ m_n + 3 | none: put into x at each η |
| Targets, commitments | T^M; 8.9 (a) | T^M_η; README 8.8–8.9 with all blocks full (S4) | T^I; 3G.3 (e) | none |
| Fusion | [FR] §5 at ℵ_ω, 8.26 conventions | [FR] §5 at ℵ_δ | [FR2] D.4 (iii) | none: each runs in its own W_η |
| Staircase bound | ρ(y*_m, α_0) < ω | < ω_{j_0+1} (P.2) | < ω_m (3H.4 (c)) | none |
| Closing (A) | 10.2A + 10.2 | P.9A = 10.2 at η | 3H.7: README 7.10 (b′)'s form for the slot P^η; 10.2 for 𝔻4^R | none; Lemma 3I.3 is the common form |
| Consumer | README Thm 7.11 at cf ω | same | same | none |

*Why the row designs need not coexist.*
- LH^0(η) says only that Opponent has no winning strategy in W_η⁺. Row's fixed moves enter only inside the proof,
  in V*_η ⊇ W_η. They are defined there from ground parameters of W_η: the design, the star set, C_m, H_m and b_m.
- The parameters for η are chosen after 𝔻4 is fixed. They may differ from one η to the next, as the three chains
  already do. The design and the star set are definable in L from η. C_m, H_m and b_m are objects of W_η. All of
  them are put into x at η.
- No chain reads another η's rows.
- At fixed points this is also [OPP11] Lemma 11.2 (a) (round 17): 𝔻4, W_η, H, R^η and the SCP proofs do not depend
  on which window design the rows use. The design enters the model side only as a parameter of (N5) and of Raise's
  positions, and the SCP's conclusions do not mention it.

*Cross-η interactions.* These all go through 𝔻4's pieces, and they are profile-only.
- (M)_θ at every successor θ < η survives every slot of every other singular, fixed or not, and P^x × R^x included
  ([EH] 2F.1 (c), Referee 6).
- The SCP and the label layer at η read the slots of smaller singulars only through their profile. See [T] Setting
  4.0, Remark (4), and [FR2] X.1 at fixed points.
- R^η_{J} has that profile for every J ([EH] 2F.1 (d)).
- So fixing the slots as in [T] 2.2, with any J_η, serves all three chains at once.

*What would be needed for a single row recipe (not needed, not claimed).* [PO]'s routing tags P.3 are written for
[FR] F.1's full blocks. 3G's raised starts are written for window designs. A common recipe is not required by
Theorem 3I.1, and I do not attempt one. [PO] §3A records that a windowed non-fixed design "looks constructible" and
is not pursued.

*Conflicts found.*
- (K1) *The slot's index set is ambiguous.* [T] 2.2 ("J* from ν's base"), with "any base j_0" in [T] §4.
  [OPP10] 10.2A and 3H.7 as written need the slot's index set to equal the side forcing's. Resolved by Lemma 3I.3.
  Recommended wording for README Def 3.3 / [T] 2.2: "R^η = R^η_{J_η} with J_η the successors above the least base".
  The choice does not matter for LH^0.
- (K1′) The base is not unique even at ℵ_ω (README §2.4 allows j_0 ∈ {1, 2, …}), so the ambiguity is general.
- (K2) *Status, not a conflict.* At non-fixed η ≠ ℵ_ω the chain carries [PO]'s items S2–S4 (see 3I.0 for their
  current status).
- (K3) *A sentence in [EH] 2F.2.* "Fixed points" there says the port needs R^η in the slot ([T] 2.2's 15:40 rule).
  Under closing (A) it does not: the π-values come from the side forcing, and Lemma 3I.3 with J_1 = ∅ gives LH^0 for
  the slot P^η. [EH]'s sentence applies only to a Row win inside W_η[X_{η⁺}] itself (the LH^glob form) (referee J).
- No other conflict. In particular, the slots are the same across the three chains, the closing is of one form, and
  the chains read no common object that they define differently.

**Lemma 3I.3 (closing (A) for any index sets) [PROVED from the product lemma, README Lemma 2.8, [G] Lemma 2.1, and
the profiles: P^η × R^η_{J_1} is (η + 1)-strategically closed (P^η's closure, [T] 2.2 / [FR2] D.5 (b), with [EH] 2F.1 (d)
for R^η_{J_1}; README Lemma 7.5 (b) is stated for the base J*), S is
λ-strategically closed over W_η[X_λ] (README §3.3), and GCH].** Let η be singular and λ = η⁺. Let the slot be
X_λ = P^η × R^η_{J_1}, where J_1 may be ∅ (the slot P^η). Let W_η⁺ = W_η[G_X][G_S].

Let R^{η,τ}_{J_2} be a side forcing of the same kind: conditions s with dom s ∈ [λ]^{≤η}, entries ⟨π_m(v)⟩_{m∈J_2}
and anti-tags (τ′_v, τ_v) with values in ω. Suppose

  ⊩_{P^η × R^{η,τ}_{J_2}} "Row wins 𝔊^{T,W}_η with the fixed moves"

over W_η. Then Opponent has no winning strategy in 𝔊^{T,W}_η in W_η⁺.

*Proof.*
- *One poset, two groupings.* For a set K of coordinates (π-levels and the τ-part), let Q_K be the poset of
  functions q with dom q ∈ [λ]^{≤η} and q(v) ∈ ∏_{k∈K} (value set of k), ordered by extension.
  - For disjoint K′, K″, the map q ↦ (q↾K′, q↾K″) embeds Q_{K′∪K″} densely into Q_{K′} × Q_{K″}. This is [OPP10]
    10.2A's proof: equal domains, and density by padding with constant values.
  - Put K = J_1 ∪ J_2 ∪ {τ}. Then both R^η_{J_1} × E and R^{η,τ}_{J_2} × R^η_{J_1∖J_2} contain a dense copy of Q_K,
    where E := Q_{(J_2∖J_1)∪{τ}}.
- *Closure.* E and R^η_{J_1∖J_2} lie in W_η and are < λ-closed there. Each has ≤ 2^η = λ entries and size λ^η = λ.
  - W_η[G_X] adds no sequences of length ≤ η over W_η, and W_η⁺ adds none of length < λ over W_η[G_X].
  - So both posets stay < λ-closed in W_η[G_X], in W_η⁺ and in every model in between.
  - V* is not between these models. But W_η[G_X][G_E] adds no sequences of length ≤ η over W_η (X is
    (η + 1)-strategically closed, and E is < λ-closed in W_η[G_X]), and V* ⊆ W_η[G_X][G_E]. So R^η_{J_1∖J_2} is
    < λ-closed in V* (referee J).
- *Genericity.* Let G_E be E-generic over W_η⁺.
  - By the product lemma, G_S × G_E is generic over W_η[G_X], and G_X × G_E is (P^η × R^η_{J_1}) × E-generic over
    W_η.
  - By the dense copies, there are G′ (R^{η,τ}_{J_2}-generic) and G″ (R^η_{J_1∖J_2}-generic) with
    W_η[G_X][G_E] = W_η[G_P][G′][G″]. Moreover G′ × G″ is generic over W_η[G_P], so G″ is generic over
    V* := W_η[G_P × G′].
- *Rise.*
  - Row wins in V* by hypothesis.
  - G″ is generic for a < λ-closed poset over V*, so Row still wins in V*[G″] (README Lemma 2.8).
  - G_S is S-generic over W_η[G_X][G_E] = V*[G″], by the product lemma.
  - S is still λ-strategically closed there, because partial plays of length < λ lie in W_η[G_X] (E is < λ-closed
    there).
  - So Row wins in V*[G″][G_S] = W_η⁺[G_E] (Lemma 2.8 again).
- *Descend.* E adds no sequences of length < λ over W_η⁺. So a winning Opponent strategy σ ∈ W_η⁺ would still win in
  W_η⁺[G_E] ([G] Lemma 2.1), which is a contradiction. ∎
- J_1 = J_2 is [OPP10] 10.2, and J_1 = ∅ is 3H.7's first bullet. If J_1 ⊆ J_2, then R^η_{J_1∖J_2} = Q_∅, whose
  conditions are pairwise compatible, so it is forcing-equivalent to the trivial forcing. E always contains the
  τ-coordinate, so it is never trivial (referee J's correction).

### S2 and S3 at non-fixed η, from §3H

**3I.4 (S2, S3 read off §3H) [SKETCH].**

[PO]'s scope items are:
- S2: [ADG] 13.1–13.2 at infinite m;
- S3: 8.26A–B at infinite m;
- S4: the commitments for F.1's rows with all blocks full.

§3H proves S2 and S3 at fixed points: 3H.2 (b), (c) and 3H.4 (a), (b), refereed by referee I.

*Where §3H uses that η is a fixed point, in those four items.*
- 3H.2 (b): the □_η-forcing allows ladders of order type ≤ ω_m < η. This is also true of P^η at non-fixed η ([PO]
  §2: "the ladder has type ≤ ω_m < η"). The R-part is < λ-closed: [EH] 2F.1 (d), at every η. g_θ(i) < ω_{i+1}: this
  is level arithmetic.
- 3H.2 (c): Jensen's □ in L⁻ and [T] 2.4's cardinal preservation. These hold for every ℵ_m < η.
- 3H.4 (a): (In1) is Lemma 8.8 at level m − 1. At non-fixed η this is [FR] §5.1 (Lemma 8.8 at every level of J),
  which [PO] row 7 cites. Also (In2) = 3H.2 (b), and the heredity of stability, which is general.
- 3H.4 (b): (M1)–(M2) at ℵ_m ([EH] 2F.1, every singular η) and the counts 3H.2 (e). The counts need GCH in W_η and
  that ℵ_m is regular. Both hold at [PO]'s star levels, by (I1). The coding of (k, f) and of the patterns below ω_m
  uses 3H.1 / 3G.5 (a); at [PO]'s rows this is [PO] P.1 (c) in place of 3H.1.

So the four items read at [PO]'s η with [FR] §5 in place of [FR2] D.4 and P.1 (c) in place of 3H.1. They are
offered for S2 and for the 8.26A–B part of S3 (S3 also contains 8.25B's pattern tasks, which are 3H.4 (d) and are not
read here). [PO] §Q and [G] §10 now treat S2–S4 directly, so this item serves only as a cross-check. I have not re-read [PO]'s fusion to check that it inserts the systems exactly as 3H.4 (c)
does. [PO] §1 says "the staircase of [FR] 5.2 with 8.26A at the levels m ∈ I_c", which matches. Hence SKETCH.

S4 is not touched: 3G.3 (e) is the commitment lemma for window designs, not for full blocks.

### The truncation 𝔻4↾ℵ_{ω_1}

*Setting.* 𝔻^{ω_1} := 𝔻4↾ℵ_{ω_1} consists of the Q(σ) and then the levels F_σ, for successors σ < ℵ_{ω_1}, with
[T] 2.2's slots at the singulars below ℵ_{ω_1}. It is a set forcing over L, as in [BD] Def B.0.
- The singulars below ℵ_{ω_1} are the ℵ_δ with δ < ω_1 a limit. All have cofinality ω, and none is a fixed point:
  the least fixed point φ_0 is far above ℵ_{ω_1}.
- So only Theorem 3I.1's first two cases occur. §3H is not used at all.
- ℵ_{ω_1} itself is singular of cofinality ω_1. It is the bound, and it needs no killer at ℵ_{ω_1+1} for a statement
  about cardinals ≤ ℵ_{ω_1}.

**Statement 3I.5 (the bounded theorem at ℵ_{ω_1}) [conditional: PROVED modulo (T1)–(T5) below. (T2) for [PO]'s chain
and (T3) beyond ℵ_ω are not written, so the statement is not yet proved].** In L^{𝔻^{ω_1}}:
- (i) ZFC + GCH hold, with the cardinals and cofinalities of L;
- (ii) every successor μ with ℵ_2 ≤ μ < ℵ_{ω_1} has a killer;
- (iii) no cardinal μ ≤ ℵ_{ω_1} is a witness for ℵ_1.

*Route, and inputs.*
- (iii) follows from (ii) by [BD] Lemma B.8 with κ = ℵ_{ω_1}. B.8 is stated for any limit cardinal κ. The limit
  ℵ_{ω_1} uses μ_i = ℵ_{i+2} (i < ω_1), all successors below the bound.
- (ii) at successors of regulars: [BD] B.3's proof. Its only [COF 2.1–2.3] case is a singular predecessor of
  cofinality > ω, which does not occur below ℵ_{ω_1}.
- (ii) at ℵ_{δ+1}, δ < ω_1 a limit: the Row win at ℵ_δ in the truncation, followed by a closing. The inputs are:
  - **(T1)** Theorem 3I.1 (a) at ℵ_δ: [G] 9.11 for δ = ω, and [PO] P.9 for ω < δ < ω_1 (with S2–S4).
  - **(T2)** Their transfer from 𝔻4 over L⁻ to 𝔻^{ω_1}.
    - For [G] 9.11 this is [BD] B.4–B.5 with B.9, written for the bound ℵ_{ω·2}. At the bound ℵ_{ω_1} it needs B.4
      re-run, not only B.1–B.2: W_{ℵ_ω} now follows the longer 𝒬 up to ℵ_{ω_1}, and B.6 (d) ("ℵ_ω is the only
      singular") fails in 𝔻^{ω_1}. **Not written.**
    - For [PO] P.9 a B.9-type verification of [PO]'s chain is needed: that it uses W_η only through facts that hold
      in the truncation. **Not written.**
  - **(T3)** A closing at each ℵ_{δ+1}. There are two options.
    - (B): in the variant 𝔻^{ω_1}_B with X_{ℵ_{δ+1}} := P^{ℵ_δ} × R^{ℵ_δ,τ} (this changes [T] 2.2's slots), [BD] B.6
      for these slots, then B.7 ([G5] Theorem 8.1 at cf ω through [OPP10] 10.1's
      interface for [PO]'s rows). B.6, B.7 and 10.1 are written at ℵ_{ω+1} only. **Not written for δ > ω.**
    - (A): Lemma 3I.3 read in the truncation, then README Theorem 7.11, which at cofinality ω needs only [G5] §§4–7
      ([BD] B.6′, P5-2). Its ℵ_ω instance is [BD] Remark B.6′ (P5-2: HOLDS WITH FIX, applied). Lemma 3I.3 holds over
      any W_η with GCH and the profiles, so this option reduces to (T4) at each ℵ_{δ+1}. **Not written for δ > ω.**
  - **(T4)** [BD] B.1–B.3 at the bound ℵ_{ω_1}, including the profiles at each ℵ_{δ+1}. **Not written** (routine).
    B.3's [COF 2.1–2.3] claim transfers: no predecessor has uncountable cofinality, and ℵ_{ω_1} gets no Build.
  - **(T5)** The literature (L) without [LIT-CF], and the notes behind README Theorem A (i)–(ii) ([BD] §7 II–III).
- Fixed points and cofinality > ω singulars below the bound: none. So neither §3G.7's residues nor FABLE17 enter.

So "no witness ≤ ℵ_{ω_1} for ℵ_1" reduces to (T1)–(T5). The new work it needs is (T2) (both chains), (T3) at the
non-fixed ℵ_δ with ω < δ < ω_1, and (T4), together with [PO]'s S2–S4. p1175adg owns BOUND.md, and nothing there is edited here.

*Update (§3J, tenth session).* Every item is now written.
- (T4), and the ℵ_ω part of (T2), are [BD] §10: B′.1–B′.4 and B′.5.
- (T3) under option (A) is [BD] B′.6 at every δ. Here it is Corollary 3J.3, cross-checked against Lemma 3I.3.
- (T1)_δ + (T2)_δ for ω < δ < ω_1 is Theorem 3J.1, with the B.9-type check Proposition 3J.2.

So 3I.5 is [BD] Theorem B′, PROVED modulo its listed inputs. Referee records: P7-1 for [BD] §10, referee K for §3J.

### Inputs of Theorem 3I.1

**3I.6 Inputs.**

- *ℵ_ω:* [G] 9.14's list (all refereed; Referees 1–17, [OPP9], [OPP10]), and [G] 9.12B ([OPP10] round 16).
- *Non-fixed η ≠ ℵ_ω:* [PO] Theorem P.9's list (i)–(iv) and Corollary P.9A.
  - [PO] referees 1 and 2 are in.
  - (i) contains S2–S4, which were SKETCH at [PO] STATUS 19:49. S1 is closed by [EH] §2F. S2 is now [PO] §Q
    (referee running), S3, S4 are [G] §10 (10.2B–10.6B, unrefereed), and P.2's zero links are [G] 10.5 (a).
    - *Update (§3J).* S2 = [PO] §Q has been refereed (PORT referee 3: no failing step, fixes applied), and S3–S4 =
      [G] §10 too ([G] Referee 18: nothing WRONG, no GAP).
  - 3I.4 is a cross-check for S2 and the 8.26A–B part of S3.
- *Fixed points of cofinality ω:* 3H.8's list, with referee I on §3H.
- *Uniform:* Lemma 3I.3 (this section, referee J: CORRECT WITH FIX, applied); README Theorem 7.11 (modulo [G5] §§4–7;
  at cofinality ω [COF] 2.1, 2.3 are not needed, [BD] B.6′),
  Remark 9.2′, Lemma 2.7, [LIT-CF].

## 3J. The chain side of the truncation 𝔻4↾ℵ_{ω_1}, and the V[K] grounds

*Written 1 Jan 2027, from 20:11 CET (tenth session). Task: (1) the chain side of [RE] 3I.5 at the non-fixed ℵ_δ,
ω < δ < ω_1 (the closing at ℵ_{δ+1} by Lemma 3I.3 inside the truncation, and a B.9-type check of [PO]'s chain);
(2) whether [FR2] D.0's V[K] grounds (i)–(ii) are needed on the 𝔻4-over-L⁻ route. Cofinality > ω is not treated
here. More sources:
- [BD] §10 (p1175adg, Phase 7, read only): Definition B′.0 (𝔻^{ω_1}), Lemmas B′.1, B′.2, B′.4, Proposition B′.6 and
  Theorem B′. [BD] §10 was written from 20:16, before this section, and it states the δ-interface (B′.4) against which
  the check below is run;
- [BD] §9 (Proposition B.9 and its tables), the ℵ_ω model of the check;
- [PO] §§1–3A and §Q (Theorem P.9 with S2 = Q.1–Q.2; PORT referees 1–3);
- [G] §10 (S3, S4; Referee 18);
- [FR] §§1–6 (good grounds, F.1–F.4, F.7);
- [EH] §2F, and [EH] §§3–7 (the L[K] line);
- [FR2] D.0–D.5 and §F; [T] Setting 4.0, Theorem 4.3, §10;
- README Theorem A, Theorem 7.11, Lemmas 2.7–2.8.*

### 3J.0 Results

- **(1) The chain side of the truncation.**
  - **Theorem 3J.1** ((T1)_δ + (T2)_δ of 3I.5). For every limit δ with ω < δ < ω_1, over W_{ℵ_δ} of 𝔻^{ω_1},
    ⊩_{X^τ} "Row wins 𝔊^{T,W}_{ℵ_δ} with the fixed moves". This is the hypothesis of [BD] Proposition B′.6 at these δ,
    and the one input [BD] Theorem B′ left open. PROVED modulo [PO] Theorem P.9's proof with its inputs as proved
    and refereed, [BD] Lemma B′.4, and Proposition 3J.2.
  - **Proposition 3J.2** ((Red)_δ, the B.9-type check). [PO]'s chain uses its ground only through weakened forms
    of B′.4's (W1)_δ–(W5)_δ and (W7)_δ. The chain is P.9 with [PO] §Q, [G] §10, [FR] §§1–5 and [EH] §2F.
    - No use is (OTHER), and nothing has to be added to B′.4.
    - B′.4 needs no change. Its well-order of H(Θ) restricts to the H(Θ′) that the chain uses. Three wording items
      are for the chain's own notes ([FR] §1 and §5.3, [PO] §1, [G] 10.5 (c)): flags F3 and F5 at η (3J.2, 3J.5).
    - PROVED: a verification by three audit readers, integrated and spot-checked here. The inherited ℵ_ω items were
      classified by transfer from B.9's tables. Referee K: CORRECT WITH FIX, applied.
  - **Corollary 3J.3** (the closing (A) at every ℵ_{δ+1}, δ < ω_1 a limit). LH^0(ℵ_δ) holds in W⁺_δ, and ℵ_{δ+1}
    has a killer in V^{ω_1}. This is [BD] B′.6 with 3J.1 (δ > ω) or [BD] B′.5 (δ = ω) as its hypothesis. I checked
    B′.6's list against Lemma 3I.3's proof step by step, and they agree.
  - **Consequence.** The chain side of [BD] Theorem B′ (= Statement 3I.5) has no unwritten input left: in
    L^{𝔻^{ω_1}}, a set forcing over L, no cardinal ≤ ℵ_{ω_1} is a witness for ℵ_1. This is modulo the listed,
    refereed inputs, and modulo [BD] §10 itself (referee P7-1: B′.1–B′.6 HOLD, with fixes applied).
- **(2) The V[K] grounds of [FR2] D.0 are not needed (Remark 3J.4).**
  - *Not for the truncation.* D.0 is a setting for fixed points only, and there are none below ℵ_{ω_1}.
  - *Not for the full refutation.* Every chain runs over W_η of 𝔻4, that is, D.0 (iii) at fixed points; §3H uses
    (iii) only, and [EH] §3's L[K] line is not cited.
  - The grounds (i)–(ii) would matter only for a V[K]-model route ([COF] 14.9's V_κ^{L[K]}), which is not the
    refutation route. The item "not covered: the grounds (i), (ii) of [FR2] D.0" (3H.0) can be dropped from the open
    list of the 𝔻4 route.
- **What p1175adg should cite:** 3J.5.

### 3J.1 Setting

- 𝔻^{ω_1} is [BD] Definition B′.0: 𝔻4↾ℵ_{ω_1} over L, with README's slots X_{ℵ_{δ+1}} = P^{ℵ_δ} × R^{ℵ_δ}_{J_δ}
  (J_δ any set of successor levels) and Build(ℵ_δ) = P_Λ^{ℵ_δ}. W_{ℵ_δ} = M_δ, W⁺_δ and the side models V*_δ are
  B′.0's. V^{ω_1} = L^{𝔻^{ω_1}}.
- Fix a limit δ with ω < δ < ω_1, η = ℵ_δ, λ = η⁺. δ is countable, so j_0 = 1 is a base ([T] Setting 4.0: 1 < δ and
  |δ| ≤ ℵ_1). Take [PO]'s setting (§1) with this base:
  - J = [1, δ), J* = the successors in (1, δ), I_m = (m, δ);
  - a star set I_c ⊆ J*, cofinal in δ, with (I1) m − 1 ∈ J* for m ∈ I_c (so m ≥ 3) and (I2) otp I_c = ω;
  - the side forcing X^τ := P^η × R^{η,τ}_{J*}, with [PO] §1's entries.
- The **δ-interface** is [BD] Lemma B′.4's list (W1)_δ–(W5)_δ, (W7)_δ for W = W_{ℵ_δ} of 𝔻^{ω_1}. It is PROVED
  there modulo its cited lemmas' local parts, [T] 4.3 (with non-trivial slots), [EH] 2F.1–2F.2 and [LIT-IT]. Referee
  P7-1's verdict: B′.1–B′.6 HOLD, with fixes applied. Since P7-1, (W2)_δ and (W3)_δ are stated for every base j_0
  of δ.

### 3J.2 The check

**Theorem 3J.1 ((T1)_δ + (T2)_δ: [PO]'s chain in 𝔻^{ω_1}) [PROVED modulo [PO] Theorem P.9's proof, with its inputs
(i)–(iv) as proved and refereed (PORT referees 1–3; S1 = [EH] §2F, Referee 6; S2 = [PO] Q.1–Q.2, PORT referee 3;
S3–S4 = [G] §10, Referee 18), [BD] Lemma B′.4, and Proposition 3J.2].** Let δ be a limit with ω < δ < ω_1,
η = ℵ_δ, W = W_{ℵ_δ} of 𝔻^{ω_1}, and J*, I_c, X^τ as in 3J.1, with base 1. Then, over W,

  ⊩_{X^τ} "Row wins 𝔊^{T,W}_η with the fixed moves (z^{ρK}, T^M_η, 𝒲)".

*Proof.* δ is a countable limit, so cf δ = ω and δ < ℵ_δ. B′.4 gives (W1)_δ–(W5)_δ and (W7)_δ for W, with base 1.
These imply the hypotheses of Proposition 3J.2 with j_0 = 1:
- (W1°)_δ is part of (W1)_δ.
- (W2°)_δ is the statement part of (W2)_δ.
- (W3°)_δ follows from (W3)_δ: a well-order of H(Θ) restricts to a well-order of H(Θ′) for every Θ′ < Θ (as
  B′.4 (W3)_δ now says).
- (W4°)_δ is (W4)_δ at the cardinals κ = ℵ_m, 1 ≤ m < δ.
- (W5°)_δ is (W5)_δ at the m ∈ I_c, which are successors in (1, δ).
- (W7°)_δ is the first clause of (W7)_δ, with J′ = J*.

Proposition 3J.2 then gives the conclusion. ∎

*Other bases.* Since P7-1, B′.4 gives (W2)_δ and (W3)_δ for every base j_0 of δ. So 3J.1 holds with [PO] §1's
arbitrary base in place of 1, with the same proof.

**Proposition 3J.2 ((Red)_δ: [PO]'s chain over any ground with the δ-interface) [PROVED: a verification. [PO]
§§1–3A, §Q, [G] §10, [FR] §§1–5 and [EH] §2F were walked line by line by three read-only audit readers, and the walk
was integrated and spot-checked by me ((a)–(c) below). The inherited ℵ_ω items ([G] 8.24A–G, 8.25E, G, 8.26A–D, [RE]
3F.2, 3E.11B), which [PO] re-reads at level m, were not re-walked at η. Their classes are transferred from B.9's
tables, with [PO] P.9's "what was actually checked" and [G] §10 for the level-local points. Referee K: CORRECT WITH
FIX, applied].** Let W be
a model, and let δ be a limit ordinal with cf δ = ω and ω < δ < ℵ_δ^W. Put η = ℵ_δ^W and λ = η⁺. Let j_0 be a base
for δ, and let J, J*, I_c and X^τ = P^η × R^{η,τ}_{J*} be as in [PO] §1, with X^τ computed in W. Let Θ be a
sufficiently large regular cardinal, as in [T] Theorem 4.3's H(Θ) (Setting 4.0 fixes a well-order of H(Θ) but does
not define Θ). Assume:
- **(W1°)_δ** W ⊨ ZFC + GCH.
- **(W2°)_δ** SCP_δ with base j_0 holds in W for the C⃗^{(i)} of (W3°)_δ, in the form of the statement clauses
  (a)–(e) of [T] Theorem 4.3.
- **(W3°)_δ** W has ⊑-coherent C-sequences C⃗^{(i)} on ω_{i+1} (i ∈ J) with C_{γ+1} = {γ}, (G1) (LIT-LHR for [F]
  §2's graphs G^{(i)}), and a well-order ◁ of some H(Θ′) with Θ′ < Θ, where Θ′ is large enough that H(Θ′)
  contains X^τ, the names and the witnesses used by the fusion (for instance Θ′ > 2^λ).
- **(W4°)_δ** □_{ℵ_m} holds in W for every ordinal m with 1 ≤ m < δ.
- **(W5°)_δ** For every m ∈ I_c, W has a graph H_m on ω_{m+1} and rows z^{(m)}_β: D_β = β × ω_m → E* ⊆ ω
  (β < ω_{m+1}; [G] 9.3's format, which [PO] P.7 (b) reads against D_β) such that (M3), (M1) and (M2) hold in W. Here (M2) is (M)^club_{ℵ_m} and (M^{<ω})^club_{ℵ_m}, with Ω(d) = d^{<ω} and values < ω_m
  ([EH] 2F.1 (b)).
- **(W7°)_δ** X^τ has the profile (P-X)_δ over W.

Then the proof of [PO] Theorem P.9, steps (1)–(7), runs over W, with its inputs (i)–(iv): S1 = [EH] §2F, S2 = [PO]
Q.1–Q.2 and S3–S4 = [G] §10. Row's fixed moves (z^{ρK}, T^M_η, 𝒲) are X^τ-names defined in W. In W[X^τ] every
assignment has a targeted match against them, and no move is faulty. So over W,
⊩_{X^τ} "Row wins 𝔊^{T,W}_η with the fixed moves".

*What each hypothesis is used for* (from the tables in (b)).
- **(W1°)_δ.**
  - The GCH counts at the star levels, in W and in W[X^τ]: ℵ_m^{ℵ_{m−1}} = ℵ_m, ℵ_m^{<ℵ_m} = ℵ_m, and
    ω_1^{ℵ_{j_0}} = ℵ_{j_0+1} ([PO] P.1, Q.5; [G] (X6), 10.3 (c)). GCH in W[X^τ] follows with (W7°)_δ.
  - The regularity of the ω_{i+1}.
  - The ground codings and bijections (b_m, the π_b, the codes of (X6)).
  - B′.4's clause "with L's cardinals" is not used.
- **(W2°)_δ.**
  - Clauses (a), (b), (c) and (e) are used explicitly ([FR] 5.3–5.5, F.2; [G] 10.5 (c)).
  - Clause (d) is used through [COF] 6.6 at limit stages (FR:435; COF:563–564), and for the ◁-least witnesses at the
    capture stages ([FR] §5.4; B.9's rows 9.9E and 9.9H, after P6-1).
  - No internal of [T] 4.3's proof is used.
- **(W3°)_δ.**
  - (A_J) for H = H^{(J,δ)}, and [COF] 10.2's colourings d^i_ζ, both from (G1).
  - The ◁-least choices ([FR] 5.3–5.4; [G] 10.4A, 10.5 (c)).
  - ◁ and the C⃗^{(i)} are put into the SCP parameter x (FR:381), so ◁ ∈ H(Θ) is needed (flag F5).
  - The genericity of the C⃗^{(i)} is not used.
  - *Flag F3 at η.* The legitimacy of the fixed moves (8.25E, B.9's row 9.4D) needs the local pull-back choice of the
    d^b_ζ: the ◁-least proper ω-colouring of G^{(b)}↾ζ ([G] 9.3–9.4D). At η, [FR] §1 leaves the d^i_ζ arbitrary
    (FREE:112), and [PO] does not fix them either. The choice uses only (G1) and ◁, so no new hypothesis is needed.
    It is a wording item for [FR] §1 and [PO] §1.
- **(W4°)_δ.**
  - It is used for (In2) = [PO] Q.1, applied to a □_{ω_m}-sequence in W at the levels m ∈ I_c ([G] 10.2C–D, 10.4A).
  - □_η in W[X^τ] comes from P^η, so it is (Z).
  - □_{ℵ_m} in W[X^τ], W[X_λ] and W⁺, which Q.2 states, is not used.
- **(W5°)_δ.**
  - (M2), and (M2′) from it by AC ([OPP7] 7.2), are used only in W ([G] 10.4B).
  - (M1) is used in W ([G] 10.4B, 10.5 (d)) and in W[X^τ] ([PO] P.7, through [G] 8.24B (i)). In W[X^τ] it holds by
    upward absoluteness: H_m, the rows and the windows J_{βθ} are ground objects, and X^τ preserves cardinals.
    Only the direction (⇒) is used.
  - (M3) is used in W, and it holds in W[X^τ] because properness of a ground colouring is absolute.
  - (M4) is not a hypothesis. It is definitional in W[X^τ] ([EH] 2F.2; [RE] 3E.11C for R^{η,τ}).
  - The counts ([EH] 2F.3, [PO] P.1) are GCH arithmetic plus facts about the rows.
  - b_m and C_m are fixed in W in ZFC: a bijection and its club (C_m = {β : b_m[β] = β × ω_m}). [G] 10.5's choice
    of θ*_m ∈ C_m at the non-star levels m ∈ J* ∖ I_c uses only these, so (W5°)_δ is needed at m ∈ I_c only.
  - *Flag F5 at η, first half.* [G] 10.5 (c)'s parameter 𝐱 lists the staircase, the systems, θ*, the codings and ◁.
    The tasks also read N_{H_m}(θ*_m), so H_m, b_m, z^{(m)} and the fold coding must be in 𝐱 too. This is free in W,
    but it is a wording item for [G] 10.5 (c).
- **(W7°)_δ.**
  - It gives that no sequences of length ≤ η are added (P.9 step (2); [G] (X2), 10.5 (e)).
  - It gives the < λ-closure of the R-factor ((IK^κ), Q.1's R-unions, [G] 10.2A), and |X^τ| = λ.
  - It follows from (W1°)_δ by [RE] 3E.11B (a), [EH] 2F.1 (d) and [COF] 5.4, which hold over any ZFC + GCH model.

*Compared with B′.4.* The hypotheses are B′.4's items with parts dropped:
- L's cardinals in (W1)_δ;
- the level-iteration structure in (W2)_δ, of which only SCP's statement is used;
- the genericity in (W3)_δ;
- (W4)_δ in V*_δ, W⁺_δ and V^{ω_1}, and at cardinals other than the ℵ_m with m < δ;
- (W5)_δ at the successors m ∉ I_c;
- (W7)_δ's second clause, about C(λ) ∗ A(λ). Only the closing uses it (3J.3).

[EH] 2F.1 states more than (W5)_δ and more than the chain uses: (M) in W[X_λ] and W⁺, (M^Ω) with a general F, and
Cor 1.4. None of these is used by P.9's proof.

On the well-order. The chain needs ◁ ∈ H(Θ) (it is put into x), so it needs a well-order of some large enough H(Θ′)
with Θ′ < Θ, as B.9's (W3°) says. B′.4's "a well-order of H(Θ)" gives one by restriction, so B′.4 needs no change
(referee K). The wording items are in the chain's own notes (3J.5).

*Proof.* The tables in (b) list every property of the ground that is used by [PO] §§1–3A, [PO] §Q, [G] §10, [FR]
§§1–5 and [EH] §2F, with its class, and the inherited ℵ_ω items by B.9's rows. Every entry is (Z) or one of the
hypotheses. Each (D4) entry reduces to one of them, and each (LK) entry is used only for ZFC + GCH content. No entry
is (OTHER). Row's moves are defined in W from the data of (W3°)_δ and (W5°)_δ, and from P^η- and R^{η,τ}-names
([PO] P.3, P.5, §2's T^M_η, [G] 10.6B's 𝒲). So they are X^τ-names in W. P.9's conclusion is a density argument over
W (step (7)). ∎

**(a) Method.** This follows [BD] 9.0. Three read-only audit readers (Claude Opus 5.5, no web) each walked one part
line by line. They recorded every use of a property of the ground (W, W[X^τ] or W⁺), with file:line, the model in
which the cited statement is stated, and a class. The classes were:
- (Z): ZFC, definitions, walk facts, and facts about a forcing over any ZFC + GCH model;
- (W1)_δ–(W5)_δ and (W7)_δ of B′.4;
- (D4): a statement about W_η of 𝔻4 over L⁻, recorded with the design fact its proof uses;
- (LK): an item stated in L[K] or V[K], recorded with the content used;
- (OTHER).

The parts were:
- *Part A:* [PO] §§1–3A (PORT:86–500). The readers followed [RE] 3G.1, 3E.8G, [COF] 5.1, 5.4, 12.8 and [FR] F.1,
  F.3 one level down.
- *Part B:* [PO] §Q (PORT:652–1005) and [G] §10 (GUESS:4598–4979).
- *Part C:* [FR] §§1–5 (FREE:86–488) and [EH] §2F (EHFULL:1025–1295).

The ℵ_ω items that [PO] re-reads at level m ([G] 8.24A–G, 8.25E and G, 8.26A–D, [RE] 3F.2, 3E.11B) were classified
by B.9's tables, with the index range changed. The last table in (b) does this.

**(b) The tables.** PO = PORT.md, G = GUESS.md, RE = REPLY.md, FR = FREE.md, EH = EHFULL.md, COF = COF.md, as of
about 20:20 CET. "V*" means W[X^τ].

*Part A: [PO] §§1–3A.*

| Item | Stated in | Ground properties used | Class |
|---|---|---|---|
| Base j_0, (β1); I_c, e: K → ω, the ladders (PO:88–118, 252–256, 306) | W | \|δ\| ≤ ℵ_{j_0}; parameters definable in L ⊆ W | Z |
| Walk facts (W1)–(W2), (W1′), 3E.8G (a) (PO:129–134, 384–398; RE:3040–3093, 2487–2506) | any ground | [COF] 6.5 (ii) (limit rule), 6.5 (d); LIT-ρ (b), (c); [F] 4.1 | Z |
| ρ-trees, pred_b, ht_b (PO:97–101) | V* | walks of P^η's □_η | Z |
| Base rows Φ^0 = [FR] F.1 with 8.24A's E-data (PO:103–112, 330) | any model with □_η and (A_J) | □_η; (A_J) from (G1); [E] 8.2 | Z, W3 |
| H_m, z^{(m)}, b_m, C_m; [EH] 2F.0–2F.3 (PO:152–171) | 𝔻4 ([EH] 2F.1) | (M1)–(M3) in W; (M4) definitional; counts by GCH | D4 → W5; W1, Z |
| □_{ℵ_m}, (In2) = Q.1–Q.2 (PO:175–178, 430) | Q.2: 𝔻4 | □_{ω_m} in W | D4 → W4 |
| SCP_δ, good ground, [FR] F.4's inputs (PO:179–188, 410, 423) | README 6.1, [T] 4.3, 5.1 (𝔻4); [FR] §1 | SCP (a)–(e); ◁; C⃗^{(i)} with (G1) | D4 → W2, W3 |
| No new ≤ η-sequences; GCH in V* ([FR] F.3 (b); 3E.11B (a); PO:187, 425–426) | any GCH ground | (P-X) | W7, W1 |
| P.1, the counts (PO:209–228) | V* | GCH; ℵ_m regular; LIT-ρ (a) | W1, Z |
| P.2, the staircase bound (PO:230–249) | W | [COF] 6.4; LIT-ρ (b); the zero links ([G] 10.5 (a)) | Z, W1, W4 |
| P.3–P.7′ (PO:251–372) | V* | definitions; injectivity; CI_η; F.1 (a), (b); 8.24B (i) with (M1); b_m, D_β | Z, W3, W5 |
| P.8, Clean^ρ (PO:374–399) | V* | (IK^κ) and 3E.11B (b) (the R-factor is < λ-closed); F.1's first bullet; (W1′) | Z, W3, W7 |
| T^M_η; the commitments, README 8.8 / 8.9 (PO:199–203, 436) | any ZFC + GCH model with □_η and (A′) | □_η; (A_J); LIT-ρ; CI_η | Z, W1, W3 |
| P.9 (1)–(7) (PO:405–437) | V* over W | the rows above, and the inherited items below | as listed |
| P.9's W_η⁺ clause; Cor P.9A (PO:419–420, 476–498) | 𝔻4 (W_η⁺, (SC1), [LIT-CF]) | not part of the Row win. In 𝔻^{ω_1} it is replaced by B′.6 (3J.3) | off the path |

*Part B: [PO] §Q and [G] §10.*

| Item | Stated in | Ground properties used | Class |
|---|---|---|---|
| Q.1 (i)–(iv) (PO:689–717) | W, V* | D⃗ ∈ W a □_{ω_m}-sequence; R-unions (< λ-closure); walks; LIT-ρ; [COF] 5.1 (ii); ω_{i+1} regular | W4, W7, Z, W1 |
| Q.2 (PO:719–733) | 𝔻4 over L⁻ | Jensen's □ in L⁻; README 3.4 | D4 → W4 (B′.4's proof of (W4)_δ is this argument, in L with B′.1) |
| Q.3–Q.9 (PO:743–1005) | V* | definitions; GCH counts; walk facts; (M3) through P.7 (b) | Z, W1, W5. Used only at cf δ > ω: here D_bad = ∅ |
| (X1)–(X6) of [G] 10.1 (G:4673–4685) | [COF] 5.4 (set in V[K]); [EH] 2F.1 (a)–(d) and README 3.4 (𝔻4); [FR] §5 (good ground); [PO] P.1 (c) | P^η's closure, attach, continuous limits; R's < λ-closure; GCH and regularity; the fusion; (M1) and (M^{<ω})^club in W; the count | Z, W7, W1, W2, W3, W5 |
| 10.2A–B (G:4694–4714) | any GCH ground ([G] 8.8 through [FR] 5.1) | GCH; [COF] 5.4; the R-factor is < λ-closed; ordinal arithmetic | W1, W7, Z |
| 10.2C–D (G:4716–4727) | W | □_{ω_m}; R-unions | W4, W7, W1 |
| 10.3, 10.4A (G:4731–4785) | W | LIT-ρ (b); the count; ◁-least choices; attach; [ADG] 13.1 (ii), (iv) | Z, W1, W3, W4 |
| 10.4B (G:4789–4809) | W | (M2′) from (M^{<ω})^club by AC; (M1); 𝒜 ∈ W | W5, Z |
| 10.5 (G:4813–4874) | W, V* | the zero links (walks); SCP (a); ◁; the count; (M1); no new ≤ η-sequences; (M4) | Z, W2, W3, W1, W5, W7 |
| 10.6A–B (G:4876–4956) | V* | LIT-ρ; [COF] 5.1; README 8.7; d^i_ζ from (A_J); CI_η from □_η ([E] 8.2) | Z, W1, W3 |

*Part C: [FR] §§1–5 and [EH] §2F.*

| Item | Stated in | Ground properties used | Class |
|---|---|---|---|
| Good ground (FR:97–103) | W | GCH; ◁; ⊑-coherent C⃗^{(i)} with C_{α+1} = {α}; (G1); (G2) = SCP (a)–(e) | W1, W3, W2 |
| F.1 (FR:147–199) | any model with □_η and (A_J) | □_η from P; LIT-ρ (a); [E] 8.2; m ≥ j_0 | Z, W3 |
| F.2 (FR:207–242) | W with (G2) | SCP (a), (b), (c), (e); C_{α+1} = {α}; ω_{m+1} regular. GCH is not used | W2, W3, Z |
| F.3 (FR:256–290) | any GCH ground | ZFC; GCH with [COF] 5.4 | Z, W1 |
| §§5.1–5.2 (FR:318–372) | any GCH ground | [G8] 8.8 "over any GCH ground", with [COF] 5.4; Cor 8.8′'s monotonicity; [COF] 6.4 | W1, Z |
| §§5.3–5.5 (FR:376–463) | W | F.2; θ* ∈ W; SCP applied to x ∋ ◁, C⃗; task membership by (a); SCP (e) and ◁-least witnesses; (d) through [COF] 6.6 (FR:435; COF:563–564); h_α(i) = χ(i) and min-C by (b); edges by (c) | W2, W3, Z |
| [EH] 2F.0–2F.1 (EH:1033–1111) | 𝔻4 | GCH; A(θ) on H_θ; 4.11B's pieces; survival through θ⁺-strategically closed segments; [LIT-CF] for the class tail | D4 → W5. B′.4's proof of (W5)_δ re-derives it in 𝔻^{ω_1} (BOUND:1141–1153), without [LIT-CF] |
| [EH] 2F.2 (EH:1116–1142) | V* | definitions; LIT-ρ; ground bijections | Z, W1 |
| [EH] 2F.3–2F.3″ (EH:1144–1250) | V* | GCH arithmetic; facts about the row design | Z, W1 |

*The inherited ℵ_ω items at a level m ∈ I_c.* These are B.9's rows with the index range changed. No entry changes
class.

| B.9 row | At η | Class: at ℵ_ω → at η |
|---|---|---|
| 9.1 (G^{(i)}, H, (A_J), d^j_ζ) | [FR] §1's objects, i ∈ J | W3°, W1, Z → the same, with (W3°)_δ |
| 9.4A–E (rows, decidability, targets) | F.1, P.3–P.5, (M4), T^M_η | Z, W1, W3°, W5° → the same. Flag F3 carries over: the local choice of the d^b_ζ uses (G1) and ◁ (see (W3°)_δ above) |
| 9.5 (no faults, 8.9 (a)) | [G] 10.6 (S4), over V* | Z, W1, W3°, W5° → Z, W1, W3. The L[K]-stated [U] 9.1 is replaced by 10.6 |
| 9.7A–C; 8.24E–G, 8.25E, G | P.7′, P.8, P.1 | W1, W5°, Z → the same |
| Lemma 9.1 (the product) | (P-X)_δ | W1, W7° → the same |
| 9.8A–B ((In1)) | [G] 10.2A–B | W1, Z → the same |
| 9.8C–D ((In2)) | [PO] Q.1–Q.2; [G] 10.2C–D | W4° → (W4°)_δ at ordinal m < δ, plus the R-unions (W7) |
| 9.8E–G | [G] 10.3, 10.4A–B | W4°, W1, W5° → the same, plus ◁ (W3) |
| 9.9A–H (the fusion) | [FR] §5 with P.2 | W2°, W3°, W1, W4°, W7°, Z → the same, with SCP_δ and base j_0 |
| 9.10C ((Cap^{sel})) | P.9 step (3) | W1–W5°, W7° → the same |
| 9.10D (the private kill) | P.8 with (IK^κ) | Z, W3°, W1, W7° → the same |
| 9.11 (1)–(7) | P.9 (1)–(7) | W7°, W1, Z → the same |
| [OPP10] 10.1 | not used: it is closing (B)'s consumer | — |

*The L[K]- and V[K]-stated items on the path, and how they reach W.*

| Item | Where | What is used |
|---|---|---|
| [COF] 5.3–5.4, 6.4–6.6, 10.2, 10.3, 10.5–10.6 (set up "in V[K]", COF:352, 988) | (X1), P.2, [FR] §5, F.1 | ZFC + GCH content about P^η and walks (5.4's proof uses only LIT-ρ, order types and the regularity of ω_{m+1}); (A_J) from (G1) |
| [COF] Cor 6.8 (b) with a base ([COF] 10.5), set in V[K][G] | [G] 10.6 | the walk recursion (agreement covering), with □_η from P^η and (A_J): Z, W3 |
| [R] Prop W; [F] Theorem 9.6's bookkeeping | [FR] F.4's list (FREE:301–304), §5.3 | ZFC facts about the rows and the fusion bookkeeping: Z |
| [G] 8.8.0 (L[K]) | 3E.11B (a), [FR] F.3 (b) | R's < λ-closure, \|R\| = λ, and no new η-sequences: (W7°)_δ |
| [G8] 8.7, 8.8, Cor 8.8′, (U2) (L[K] at ℵ_ω) | [FR] §5 | 8.7 is ZFC; 8.8 is stated over any GCH ground; 8.8′ only for monotonicity; from (U2), its four changes and the large-min-C argument, with SCP (a) and (e) in place of SCP_ω in L[K] |
| [U] Prop 9.1 = 8.9 (a) (L[K]) | replaced | by [G] 10.6 over V* |
| [RE] 3C.2 (c), inside 3E.5″ (a) | 3E.8G (a) | replaced at η by [COF] 6.5 (ii) (RE:3056) |

**(c) What I checked myself.**
- FR:376–386. ◁ and C⃗ are put into x, so ◁ ∈ H(Θ) is needed (flag F5).
- COF:352–362, the setting of [COF] 5.3–5.4 ("In V[K], P is …"). The proof of 5.4 uses only LIT-ρ, order-type
  computations and the regularity of ω_{m+1}. So 5.4 holds over any GCH ground, and that is how [PO] and [G] §10 use
  it.
- COF:560–566, [COF] 6.6 at limits.
  - (0, n, k) ∈ M′^{(n+1)} uses δ ⊆ M′_0. With j_0 = 1 this holds: δ < ω_1 = ω_{j_0}, and ω_{j_0} ⊆ M′_ν on B_pre.
  - p_λ ∈ M′ at limits uses clause (d).
- GUESS:4789–4809 (10.4A–B). The recursion runs in W_η, with ◁-least choices and 10.2D's □_{ω_m}-sequence. 10.4B uses
  (M2′) in W only.
- PORT:405–437 against PORT:476–498. P.9's Row win is stated in V*_η. Its W_η⁺ clauses and P.9A are separate
  conclusions.
- Where the readers overlap, they agree:
  - (M2) is used only in W (B, C);
  - (M1) is used in V*, and holds there by absoluteness (A, C);
  - nothing is specific to δ = ω (A, B, C). cf δ = ω is used, by P.3–P.5 and P.8 (D_bad = ∅) and by [G] 10.6B, and
    it holds at every countable limit δ;
  - the base j_0 = 1 suffices (A, B, C). The dependent steps are P.1, P.2, (I1) (m ≥ 3), Q.5–Q.6 (inert here),
    [G] 10.5 (a) and 10.6A, and [COF] §10's "for δ < ω_2, j_0 = 1 is a base".
- Two small remarks from the readers, neither on the path:
  - Q.2 names W_η[X_{η⁺}], which (W4)_δ does not list. Part B never uses it.
  - [G] §10's source list names [RE] 3G.6, which its body does not cite.

### 3J.3 The closing at ℵ_{δ+1}

**Corollary 3J.3 (closing (A) at every ℵ_{δ+1} in 𝔻^{ω_1}) [PROVED modulo [BD] Proposition B′.6 with its list, and
its hypothesis: Theorem 3J.1 for ω < δ < ω_1, [BD] Corollary B′.5 for δ = ω].** Let δ < ω_1 be a limit and
η = ℵ_δ. Then:
- LH^0(η) holds in W⁺_δ of 𝔻^{ω_1};
- P_Λ^η adds a killer of ℵ_{δ+1} over W⁺_δ;
- that graph is a killer of ℵ_{δ+1} in V^{ω_1}.

*Proof.* Apply B′.6 with J′ := J* of 3J.1 for δ > ω, and J′ := [G] 9.1's index set for δ = ω. Its hypothesis
"⊩_{P^η × R^{η,τ}_{J′}} Row wins with the fixed moves, over W_η" is Theorem 3J.1, resp. B′.5. ∎

*Cross-check of B′.6 against Lemma 3I.3's proof.* For each step of 3I.3's proof, the fact used and where 𝔻^{ω_1}
supplies it:

| Step of 3I.3 | Fact used | In 𝔻^{ω_1} |
|---|---|---|
| One poset, two groupings | dense copies of Q_K ([OPP10] 10.2A's proof) | ZFC |
| Closure, in W_η | E and R^η_{J_1∖J_2} lie in W_η, are < λ-closed, and have size λ^η = λ | GCH in W_η (B′.1) |
| Closure, upwards | W_η[G_X] adds no ≤ η-sequences; W⁺_δ adds no < λ-sequences over W_η[G_X] | (P-X)_δ; B′.2 (d) |
| Closure in V* | R^η_{J_1∖J_2} is < λ-closed in V* | (P-X)_δ for the side forcing (it adds no ≤ η-sequences), with the first row. 3I.3 itself gets this from the slot's closure and E's < λ-closure in W_η[G_X]; the supplier here is different, and also valid |
| Genericity | the product lemma | ZFC |
| Rise | Row wins in V* (the hypothesis); README Lemma 2.8, twice; S is λ-strategically closed over V*[G″] | Theorem 3J.1 or B′.5; B′.2 (d), with E < λ-closed in W_η[G_X] |
| Descend | [G] Lemma 2.1; E adds no < λ-sequences over W⁺_δ | the closure rows |
| The killer | README Theorem 7.11 at cf ω, over W⁺_δ ⊨ ZFC + GCH | B′.1; only [G5] §§4–7 is needed |
| Survival | README Lemma 2.7; the tail after P_Λ^η adds no subset of λ | B′.2 (b), through a set tail |

So B′.6's list is complete, and it agrees with 3I.3. Three remarks:
- *The form of the hypothesis.* B′.6 needs the hypothesis for every P^η × R^{η,τ}_{J′}-generic over W_η. Theorem 3J.1
  gives it in that form: P.9's conclusion is a density argument over W_η (step (7)), and Row's moves are names
  defined in W_η.
- *Index sets.* B′.6 allows any J_δ for README's slot and any J′ for the chain. No matching is needed (Lemma 3I.3;
  [RE] 3I.2 (K1)). At ℵ_ω the chain's index set is [G] 9.1's; for δ > ω it is J* with base 1. README's J_δ is
  whatever [T] 2.2 fixes.
- *Closing (B) is not needed.* A variant with X_{ℵ_{δ+1}} := P^{ℵ_δ} × R^{ℵ_δ,τ} would need [OPP10] 10.1 (the
  interface of [G5] Theorem 8.1) at ℵ_δ, and that is written at ℵ_ω only. B′.0's remark that §10 holds for any
  mixture of the two slots is about the model side (B′.1–B′.4). The consumer side would still need 10.1 at ℵ_δ.
  Closing (A) avoids this. Nothing else in 3I.5 (T3) (B) is used.

So, at every limit δ < ω_1, (T3) of 3I.5 holds under option (A). With [BD] B′.1–B′.3 ((T4)), B′.5 ((T2) at ℵ_ω),
Theorem 3J.1 ((T1)_δ + (T2)_δ) and B.8, the chain side of [BD] Theorem B′ is complete.


### 3J.4 The V[K] grounds of [FR2] D.0

**Remark 3J.4 (the V[K] grounds are not needed on the 𝔻4-over-L⁻ route) [PROVED: a check of the dependency
lists].**
- **(a) The truncation.** [FR2] D.0 is a setting for fixed points η ∈ F of cofinality ω only. 𝔻^{ω_1} has no fixed
  points: ℵ_δ > δ for every δ < ω_1, and φ_0 > ℵ_{ω_1}. So D.0 does not enter [BD] Theorem B′ in any of its three
  grounds.
  - The non-fixed analogue of a V[K] ground is [FR] F.5's V[K] ([FR] §1, Example (i)). It is not used either.
  - [PO] P.9 is stated over W_η (§1). Theorem 3J.1 reads it over W_{ℵ_δ} of 𝔻^{ω_1} through the δ-interface, which
    B′.4 proves for that model directly.
  - The V[K]-stated items on the path ([COF] §§5–6 and 10, [G] 8.8.0, [G8] 8.7–8.8′ and (U2)) are used only for
    ZFC + GCH content (3J.2 (b), last table).
- **(b) The full refutation.** README Theorem A (v) / Remark 9.2′ needs LH^0(η) in W_η⁺ of 𝔻4 over L⁻, at every
  singular η. This is a statement about 𝔻4's own models, so only ground (iii) is involved.
  - At the fixed points of cofinality ω, §3H is written over (iii) only ("Conventions at η": "The ground is W_η of 𝔻4
    over L⁻, that is, [FR2] D.0 (iii)"). Its inputs (3H.8) are cited in their (iii)-forms:
    - the fixed-point fusion is [FR2] D.4 (iii) and D.5 (b). In case (iii), D.4's SCP is [T] 10.3 / 10.7 ([T]
      §10's level iterations), not [COF] 13.3 / 13.16;
    - the texts of [COF] 13.4 / 13.17 enter D.4 (iii) only as proof texts, re-run with [T] 10.4 / 10.8's replacements
      (D.4's proof, first line). §3H cites 13.17 in three places: the ZFC facts it lists as valid at every level
      (continuous limits, attach, ladders of type < η; 3H.2), its staircase construction (3H.4 (c)), and 3H.8's list
      under the fixed-point fusion. Each is a proof text;
    - the (M)-side is [EH] §2F (2F.1–2F.2), which is the 𝔻4 line ([EH] §§1–2, the A(θ) stages).
  - [EH] §§3–7, the L[K] line, is labelled "not needed for 𝔻4" in [EH] §0 (EHFULL:150 at about 20:45). §3H does not cite it.
  - §3G.1's setting allows all three grounds of D.0. §3H, which is what Theorem 3I.1 uses at fixed points, fixes
    (iii).
  - At ℵ_ω and at the other non-fixed points the chains ([G] §9, [PO]) are stated over W_η of 𝔻4. Their L[K]- and
    V[K]-stated inputs enter only through ZFC content, or through hypotheses that W_η supplies ([BD] 9.2's L[K]
    table; 3J.2 (b)).
- **(c) What the item would take, if it were wanted.** The grounds (i)–(ii) matter only for a different model:
  [COF] 14.9's V_κ^{L[K]} (README Cor 7.20 (b)'s last clause), a one-model route without 𝔻4's A(θ) stages.
  - There the (M)-side has no source. V[K] has no A(θ), and [EH] §6 leaves f_m undecided in L[K] ([EH] §6's verdict, EHFULL:2048 at about 20:45).
  - A chain over (i)–(ii) would need [EH] §3's Komjáth line at ordinal levels, with rows and targets built on the
    LHR graphs G^{(m)} instead of H_m. That is a different chain.
  - It is not on the refutation route, and I do not pursue it.

So the item in 3H.0's "Not covered" list, "The grounds (i), (ii) of [FR2] D.0 (V[K] over L)", can be read as "not
needed". A README draft (../README.md, read at about 20:15) carried the same line about §3H. It is no
longer there at about 20:45. The item can be dropped from the open list of the 𝔻4 route, for the truncation and for
the full refutation alike.

### 3J.5 What p1175adg should cite

For [BD] §10 (Theorem B′), the chain-side inputs are these.
- **(T1)_δ + (T2)_δ, ω < δ < ω_1: [RE] Theorem 3J.1.** "Let δ be a limit with ω < δ < ω_1, η = ℵ_δ,
  W = W_{ℵ_δ} of 𝔻^{ω_1}, J* the successors in (1, δ), and X^τ = P^η × R^{η,τ}_{J*} ([PO] §1's entries). Then,
  over W, ⊩_{X^τ} 'Row wins 𝔊^{T,W}_η with the fixed moves (z^{ρK}, T^M_η, 𝒲)'."
  - Label: PROVED modulo [PO] P.9's inputs as proved and refereed, [BD] B′.4, and [RE] Proposition 3J.2.
  - This is B′.6's hypothesis with J′ = J*.
- **The check: [RE] Proposition 3J.2 ((Red)_δ).**
  - The chain uses W only through (W1°)_δ–(W5°)_δ and (W7°)_δ, each a weakening of B′.4's item.
  - So B′.4 needs no new item.
  - B′.4's (W3)_δ needs no change: a well-order of H(Θ) restricts to one of H(Θ′), and B′.4 now says so. The wording
    items (flag F5: ◁ and the chain's parameters must lie in H(Θ); flag F3: the local choice of the d^b_ζ) belong
    to the chain's notes: [FR] §1's good-ground definition (FREE:97) and §5.3 (FREE:381), [PO] §1, and [G] 10.5 (c)'s
    𝐱.
  - Optional, for the reader: a line in (W5)_δ that (M1) and (M3) pass to V*_δ by upward absoluteness, and that
    b_m, C_m are fixed in W in ZFC.
- **The closing: [RE] Corollary 3J.3**, which is B′.6 with 3J.1 or B′.5. The cross-check in 3J.3 finds B′.6's list
  complete.
- **Not needed: [RE] Remark 3J.4**, for Theorem B′'s "Not needed" list. It covers [FR2] D.0's grounds (i)–(ii), [FR]
  F.5's V[K], [EH] §§3–7 (the L[K] line), closing (B), and [OPP10] 10.1 at ℵ_δ.
- **[LIT-CF].** Theorem B′ is stated without [LIT-CF]. The [LIT-CF]-dependent inputs of [PO]'s chain are all
  replaced in 𝔻^{ω_1}:
  - Q.2's use of README 3.4, by B′.1 and (W4)_δ;
  - [G] 10.1 (X3)'s use of README 3.4, by (W1)_δ;
  - [EH] 2F.1's class tail, by (W5)_δ's set-tail proof.

  So 3J.1 uses no class forcing (3J.2 (b), Parts A–C).
- In Theorem B′'s input list, "(T1)_δ + (T2)_δ … **This is the one open input**" can be replaced by a citation of
  3J.1–3J.2. Referee K's verdict is in (§6): CORRECT WITH FIX for 3J.1, 3J.2, 3J.4 and 3J.5, and CORRECT for 3J.3,
  with all fixes applied.

## 4. Status table

| item | label |
|---|---|
| Remark 1.1 (label layer of 𝔊^T, in L[K][G_P], not L[K]) | PROVED (from LABEL.md) |
| U1 false sentence at cf ω / repair | PROVED / PROVED relative to [Elc26] §1 (second session) |
| U2, U3 | SKETCH |
| U4 | unchanged (third-party) |
| U5 count λ / Lemma 2.1 / repair / (W) for H (Lemma 2.2) | PROVED / PROVED / SKETCH / PROVED (second session) |
| Lemmas 3.1, 3.2, 3.3, Cor 3.4, Lemma 3.5 | PROVED |
| Observation 3.6; 3.7 | SKETCH; first two bullets of 3.7 PROVED (Cor W.1, third session) |
| Remark 3.8 | PROVED (p1175game 2.4) |
| Lemma Q.1, Cor Q.2 (second session) | PROVED, vacuous |
| Lemma Q.3 (shared commitment impossible), Lemma Q.4 | PROVED |
| §3A model-side capture count | SKETCH |
| (Q3*) | open |
| §3B.1 reading σ (via OPP Theorem M, Cor M.1) | PROVED (cited) |
| Proposition W, Corollary W.1 (Obs 3.7's window bound) | PROVED (third session) |
| Remark W.2 (depth ≥ 2 gives no better certified bound) | bound PROVED; failure of better bounds SKETCH |
| Theorem U ((UC) ⇒ Row wins 𝔖^{0,T}); near-necessity of (UC) | PROVED |
| Answer to (2) (one-cardinal count / rest) | PROVED / SKETCH |
| "What (UC) asks of a capture" (the arms / the conclusion) | PROVED via OPP2 O5 / HEURISTIC |
| Lemma Γ (Γ_n thin); absorption (i), (iii); the bound in (ii) | PROVED |
| absorption: "the target is not refuted" | HEURISTIC |
| (UC) in L[K][G_P]; 𝔖^υ for binary codes υ | open |
| relation to OPP2 O5 (Theorem-B rows and (SL_I)) | PROVED (from Prop W) |
| self-witnessing obstruction; U² trick; generic colourings with promises | SKETCH; SKETCH (referee); HOPE (obstacles (a) and the first half of (b) PROVED, the rest of (b) HEURISTIC) |
| relation to PCF.md (window systems) | PROVED (comparison of definitions) |
| Lemma 3C.1 ((W) for π-rows and anti-tagged rows; covering and count) | PROVED (fourth session; all §3C PROVED items refereed, fixes F1–F5 applied) |
| Lemma 3C.2, Cor 3C.2′ (⊴; no accidental old-layer points) | PROVED |
| Lemma 3C.3 (interval killing; W′(ν); ⊴-windows; block m + 1) | PROVED modulo GUESS 8.8, OPP3 F2, F4 |
| Theorem 3C.4 (◇-reduction of ⊩ (RL^π) to (LIVE)) | PROVED modulo (Stat), (Sp), GUESS 8.8, [Sh922] |
| Prop 3C.5 (a), (b), (e) / (c) / (d) window-LIVE, ⊴-capture | PROVED / PROVED / ⊴-capture REFUTED against ℓ (3D.2′); window-LIVE for ordinary arms = LIVE^ex, OPEN |
| Remark 3C.6 (fixed shared coordinates cannot be killed) / top-dependent part | PROVED / HEURISTIC |
| §3C.7 (a) late θ*; (c) Fodor count; (d) ⪯ monotone; (e) upper tags keep (W) | PROVED |
| §3C.7 (d) ⪯-stabilisation and ⪯-capture; I2 on this line | REFUTED (OPP5 Prop S; 3D.2 (e)) |
| §3C.8 (a) uniform parity cleaning removes E5's counting / (b) pinning: (RL^π) implies Row wins the A-game | PROVED modulo (Sp) (PROVED for ⊴-arms) / PROVED (referee 2) |
| §3C.8 (c) ⊴-stabilisation inside the fusion | REFUTED as a route to window-LIVE (3D.2′ (b)) |
| Lemma 3D.1 (otp along ⊴ kills level m + 1) / Remark 3D.1′ (thresholds) | PROVED / facts PROVED, conclusion HEURISTIC |
| Prop 3D.2 (early-split label ℓ: no same-label ⪯-arm is H-adjacent to the top; matching arms split early in T_1) | PROVED modulo LABEL 3.1 (with proof), 4.3, 4.4, GUESS 8.8; L[K] fusions (referee 3), and W_η by 3E.3 (c) (referee A) |
| Cor 3D.2′ (window-LIVE for ⊴-arms fails; 3C.8 (c) refuted; forced old-layer incoherence) | PROVED |
| Theorem 3D.3 (exact-window ◇-reduction for (U2)-arms) | PROVED modulo (Stat), (Sp), GUESS 8.8, [Sh922] |
| 3D.4 (a) parity not a chromatic choice / (b) shift attack on the π-rows' E | PROVED / computation PROVED |
| 3D.5 (R1.2) parity-cone liveness, (R1.3) pattern transfer for non-π replies | OPEN |
| 3D.6 ℓ + OPP5 Cor Z5: no same-label tagged neighbour in OPP5's forced-⊴ cases | PROVED |
| Lemma 3E.1 (Stat): Solovay-partition bookkeeping | PROVED modulo LABEL 3.1 (a), (d), 4.3 (b), GUESS 8.8 / 8.8.0 (c), [Sh922] (referee A) |
| Lemma 3E.2 (Sp): spacing club; F4 in full / Cor 3E.2′ ((R0) discharged) | PROVED modulo LIT-ρ, [F] 4.1 (iii), LABEL 4.3, OPP3 F2, F3, 3E.1, (IK) (referee A, fixes applied) |
| Prop 3E.3 (3E.1, 3E.2 and 3D.2 hold in W_η[P^η × R^η]; B_0 internals from TOWER 4.3) | PROVED modulo GUESS 8.15, TOWER 4.3 with proof (referee A, fixes applied) |
| Prop 3E.4 (a) early-split points must be cleaned / (b) F4 cannot / (c) level tags clean them | PROVED modulo 3D.2 (referee B) |
| Lemma 3E.4′ (top-side cleaning of shared points iff cone property) | PROVED (referee B) |
| Prop 3E.5 (a) E-tags on blocks m, m+1 / (b) matrix reading of level-≤ m points / (c) residual | PROVED modulo [G] 8.24A–B, ADG 11.2 / GAP for first coordinates, superseded by 3E.8 / PROVED with fixes (referee B) |
| Lemma 3E.5′ (constant-value <_{m+1}-chains of type ω_m) / its bearing | PROVED modulo GUESS 8.8, 8.11, F1_m (fixes applied) / HEURISTIC (referee B) |
| Prop 3E.5″ (Res^{m+1} = ∅ in the <_m-cone, m ≥ 2; the top witnesses it) / capacity | PROVED (referee C, fixes applied) / remark |
| 3E.6 [F13] I6: (a), (b); count and timing in (c) / conclusion | PROVED / remark |
| Def 3E.8A, Lemma 3E.8B (κ̂-rows; windows shrink; blocks m, m+1 absolute) | PROVED modulo GUESS 8.1, 8.24B, ADG 11.2 (referee D) |
| Lemma 3E.8D, Thm 3E.8E ((Clean_m) in GUESS 8.24H may be weakened to (Clean^κ_m)) | PROVED modulo 8.24H's inputs, 8.24F–G as written (referee D) |
| Cor 3E.8F (Clean ⟹ Clean^κ; what is removed; critical residue = level-(m+1) cross-reads) | PROVED (referee D) |
| Prop 3E.8G (critical points private in the <_m-cone; the shared critical set otherwise) / private kill by anti-tags | PROVED / SKETCH (referee D) |
| 3E.8H (Clean^{joint}) of GUESS 8.25.3 ⇐ (Clean^{κ,joint}) with κ̂-rows / count remark | PROVED via 3E.8E (referee D) / HEURISTIC |
| 3E.8I spreading and pattern reads fail at the critical residue | counts PROVED; conclusions remarks |
| 3E.10A [F14] J5: the constant region (a)–(c) / occurrence (d) | PROVED / OPEN (referee E) |
| 3E.10B J5's points harmless for the κ̂-rows (natural ψ-convention) | PROVED (referee E, corrected) |
| 3E.10C [F14] J7: 3D.2, 3D.2′ hold for [FR] §5's fusion in W_η | PROVED modulo TOWER 4.3, [FR] §§5.3–5.4 (referee E) |
| 3E.11B, C R^{η,τ} and Φ^{κτ} legal; nothing is lost | PROVED (referee F) |
| 3E.11D private kill (IK^κ) in 𝔻4 for arms in the <_m-cone of a limit stage | PROVED modulo 3E.8D, 3E.8G (a), [COF] 6.5, [FR] 5.4 (referee F) |
| 3E.11E (Cap^{joint}_{<m}) ⟹ (Res^{joint}) ⟹ (Clean^{κ,joint}) for Φ^{κτ} ⟹ Row wins (8.24H*) | implications PROVED (referee F); the hypotheses OPEN |
| 3E.11F one anti-tag in block m + 2 suffices (via [OPP8] Prop 8.1) | PROVED modulo [OPP8] 8.1 (unrefereed here) |
| 3F.1 staircase interface (St) ⟹ y* <_m w_ν (limit ν), y* <_m α; (St) for [F15] L1 given (In1), (In2)'s ρ-clauses | PROVED (referee G) |
| 3F.2 (In3) at limit stages: [FR] 5.4's capture runs in ⊑_m; step (1) unavailable only at successor stages; limit-stage bookkeeping fix | PROVED modulo (St), L1's stability, task membership (step (4)) (referee G) |
| 3F Consequence: L1 + (In2) + (M1)–(M2) ⟹ Clean^κ arms for the selected task ⟹ Row win via 8.24H* | conditional (referee G) |
| 3F.3 (In1) = [G] Lemma 8.8 at level m − 1 | PROVED (referee G) |
| 3G.1 (W1)–(W3) walk facts; Prop 3G.1 position shift in P_{m+1} at fixed points; level tag not ω-valued at misaligned limits | PROVED (referee H) |
| 3G.2–3G.3 I-windowed rows Φ^W: raised starts form a window design; Theorem B, D.3 (b), 8.24B, commitments for Φ^W | PROVED; (c), (d) modulo (M1), (M3) at ℵ_m (referee H) |
| 3G.4 windowed tail kill: limit-stage arms in the <_m-cone are Clean^W at cf-ω fixed points | PROVED modulo its list (referee H) |
| 3G.5 8.24D–H* at cf-ω fixed points: (Cap^{sel}) at η ⟹ Row win ⟹ LH^0(η) | implications PROVED modulo 3G.6's scope items (referee H); hypothesis now Prop 3H.5, scope items closed in 3H.9 |
| 3G.6 item table: (St) with ρ(y*_m, α_0) ≤ m·2; (In1), (In3), R^{η,τ} legality, 3E.8G (a) transfer; (R0), 3E.10C not needed | as labelled there |
| 3G.7 cf > ω: node side inside intervals PROVED; cf-ω full blocks by a ladder tag SKETCH; first coordinates and full blocks of uncountable cofinality OPEN | as stated |
| 3H.1 the count: 3G's design is an instance of EHFULL 2F.3″ (injective steps, (S0), x/α clause) | PROVED (referee I: CORRECT WITH FIX, applied) |
| 3H.2 (In1), (In2), □_{ℵ_m}, (M1)–(M4) at ordinal levels m ∈ I | PROVED modulo cited results (referee I: CORRECT WITH FIX, applied) |
| 3H.3 [G] 8.24C at η | PROVED modulo [FR2] D.4 (referee I: CORRECT WITH FIX, applied) |
| 3H.4 staircase over J with diagonal systems at m ∈ I; (St) at η; capture | PROVED modulo 3H.2–3H.3, [FR2] D.4, §3F (referee I: CORRECT WITH FIX, applied) |
| 3H.5 (Cap^{sel}) at every cf-ω fixed point | PROVED modulo 3H.4 (referee I: CORRECT WITH FIX, applied) |
| 3H.6 Row wins 𝔊^{T,W}_η in W_η[P^η × R^{η,τ}] at cf-ω fixed points | PROVED modulo 3H.8's inputs (referee I: CORRECT WITH FIX, applied) |
| 3H.7 LH^0(η) at cf-ω fixed points, both slots | PROVED modulo 3H.6 and the transfer lemmas (referee I: CORRECT WITH FIX, applied) |
| 3I.1 Row wins and LH^0(η) at every singular η of cofinality ω, in README's 𝔻4 | PROVED modulo the three chains' inputs ([PO] S2–S4 at non-fixed η; now PORT §Q, GUESS §10) (referee J: CORRECT WITH FIX, applied) |
| 3I.2 the three chains fit one 𝔻4; conflict K1 (index set of the slot's R^η) | no conflict beyond K1 (wording); K3 noted (referee J: CORRECT WITH FIX, applied) |
| 3I.3 closing (A) for any index sets | PROVED (referee J: CORRECT WITH FIX, applied) |
| 3I.4 §3H's S2, S3 read at non-fixed η | SKETCH |
| 3I.5 truncation 𝔻4↾ℵ_{ω_1}: no witness ≤ ℵ_{ω_1} for ℵ_1 | conditional on (T1)–(T5) (referee J). Since §3J and [BD] §10 every item is written: it is [BD] Theorem B′, PROVED modulo its listed inputs |
| 3J.1 [PO]'s chain over W_{ℵ_δ} of 𝔻^{ω_1}, ω < δ < ω_1 ((T1)_δ + (T2)_δ) | PROVED modulo [PO] P.9's refereed inputs, [BD] B′.4 and 3J.2 (referee K: CORRECT WITH FIX, applied) |
| 3J.2 (Red)_δ: [PO]'s chain uses the ground only through the δ-interface | PROVED: a verification, by three audit readers, integrated here; inherited ℵ_ω items by transfer from B.9 (referee K: CORRECT WITH FIX, applied) |
| 3J.3 closing (A) at every ℵ_{δ+1} in 𝔻^{ω_1} | PROVED modulo [BD] B′.6 and its hypothesis (3J.1, or B′.5 at ℵ_ω) (referee K: CORRECT) |
| 3J.4 [FR2] D.0's V[K] grounds are not needed on the 𝔻4 route | PROVED: a dependency check (referee K: CORRECT WITH FIX, applied) |
| (Cap_{<m}) (capture in the <_m-cone) or Row-side cross-read avoidance, for infinitely many m jointly | OPEN |

## 5. Task 3: what a win gives for #1175, and what it does not

**What it gives [SKETCH, conditional].** Assume:
- (1) V ⊨ GCH; for instance V = L[K][G_P] (LABEL.md), a cardinal-preserving forcing extension of L;
- (2) in V, Row has a winning strategy in 𝔊^{T,W}_{ℵ_ω}, e.g. the H-realisation rows with (W) (§2) **and** a positive
  answer to (Q3*);
- (3) U1–U5 hold, with the repairs of §2 (U5 via (W)).

Then a forcing extension V[F] has the same cardinals, satisfies GCH, and contains a triangle-free graph 𝒦 on
ℵ_{ω+1} with χ(𝒦) = ℵ_{ω+1} in which every g: ℵ_{ω+1} → ω1 has a countable column (C).
- Hence 𝒦 has **no** subgraph of chromatic number exactly ℵ1. A proper ω1-colouring of such a subgraph extends to
  g, and its column colours the subgraph properly with ω colours.
- So 𝒦 is a killer of ℵ_{ω+1}: in V[F], ℵ_{ω+1} is not a witness for κ = ℵ1.
- Consistency is relative to ZFC alone, since V[F] is a forcing extension of L.
- Then "Row wins 𝔊^{T,W}_{ℵ_ω}" would be independent of ZFC + GCH relative to large cardinals: in the Eskew–Hayut
  model (K) holds at ℵ_ω, so Opponent wins with labels alone (p1175d Cor 8.8.1 and Thm 8.6). (p1175game 1.3 and
  p1175e 8.4 do not apply at ℵ_ω: they need an ω1-strongly compact κ ≤ η, hence a measurable ≤ η, so they
  apply only at η such as κ^{+ω}.)

**What it does not give.**
- **No cofinality-ω1 case.** ℵ_{ω1+1}, ℶ_{ω1}⁺, and every η⁺ with cf η > ω are untouched:
  - 𝔊_η, the phase scheduling of U3 and Theorem D all use cf η = ω;
  - p1175d (Q1) needs a cofinality-ω1 game, and (K) at ℵ_{ω1} has not been studied.
- **No other singular successors.** Theorem D is proved only at ℵ_ω, in NOTK's model. ℵ_{ω·2+1} and the like would
  need their own analogue.
- **Not all successors at once.** (Q7) and (Q8) remain: killers at the regular successors ([Elc26]'s model M) and at
  ℵ_{ω+1} in one model are not provided, and neither is anything above ℵ_{ω+1}. So a win does not refute #1175 at
  κ = ℵ1. It gives one failing successor, ℵ_{ω+1}, in one model.
- **Nothing in L itself.** Theorem D holds in L[K], not in L. Whether χ(N_{ℵ_ω}) > ℵ_ω in L (p1175d (Q2)) is still
  open.
- **Nothing for κ > ℵ1.** The replies are ω1-valued because the target is ℵ1.

## 6. Referee record

**Blind referee, 1 Jan 2027 (Claude Opus 5.5, read-only, no web; given the file paths and attack points only).**
Verdict: **every PROVED item in §3 HOLDS** (Lemmas 3.1, 3.2, 3.3, Corollary 3.4, Lemma 3.5), and so do the PROVED
parts of U1 (counterexample) and U5 (the count λ; Lemma 2.1). No SKETCH item contains an outright error except the
last bullet of Observation 3.6. Fixes, all applied above:
- Remark 1.1 (FIXABLE): it lives in L[K][G_P], not L[K] (H and the rows come from the P-generic □; Transfer moves
  only χ(N_η)); constant replies need equal constants, so colour by (k_a, r_a).
- Corollary 3.4 *Meaning* and §0 overclaimed ("genuinely new", "does not follow from χ = η⁺"): only the code step is
  shown to fail. Softened. GCH added.
- Lemma 3.5: vertex 0 made the hypothesis vacuous; restated with ω + 1 labels. Its moral is now "at each winning
  step some same-label window is < ℵ_lev".
- Observation 3.6: the last bullet was wrong (Lemma 3.3 does not forbid all windows < ℵ_lev); "level ≥ n+1"; the
  ℵ_n-visibility count is an [Elc26]-trial heuristic, not LABEL's capture. Corrected and labelled heuristic.
- U1: write t_{μ_m}. U5 repair: transport rows into E* = {4, 6, …}. Lemma 2.1: same slot. (W): level 1 is ρ < ω_1;
  ψ from the same ρ as H. Reduction and §5: U1–U5, not U1–U4; graph renamed 𝒦; models L[K][G_P] and V[F].
- §5, last bullet (FAILS as written): no ω1-strongly compact κ ≤ ℵ_ω exists (it would give a measurable ≤ ℵ_ω), so
  p1175game 1.3 does not apply at ℵ_ω. Replaced. The referee also wrote that no Opponent win at ℵ_ω is known; that
  is not right, since p1175d Cor 8.8.1 gives one in the Eskew–Hayut model, and the bullet now cites it.

**Second blind referee, 1 Jan 2027 (Claude Opus 5.5, read-only, no web; file paths and attack points only).**
Scope: Lemma 2.2, the U1 recheck, Lemma Q.1, Corollary Q.2 here, and everything PROVED in KC.md.
- Verdict: **every PROVED item HOLDS mathematically.** No arithmetic or quantifier error was found, and no missing
  case: i = 1, P_0/P_1 and finite S were all checked.
- Lemma 2.2 HOLDS. Fixes applied:
  - discard produced sets of size > ℵ_i;
  - note that the proof uses the inside of Theorem B's proof, (2.5) and GCH;
  - J_ba = J¹ × A holds by definition.
- U1 recheck HOLDS WITH FIX. The step "unions stay good" silently used the false third fact. It now gives the real
  reason: every test of a fusion union is fully covered by one earlier stage. Also, the "new ladders" claim concerns
  §§3–5.
- Q.1 and Q.2 HOLD. Q.2 needs CH (present). **Most serious issue, fixed:** "commitment" had two senses. Q.1's
  hypothesis is one global family; (W) of Lemma 2.2 is per row and does not give it. §0, Lemma 2.2 and §3A now say
  so explicitly.

**Third blind referee, 1 Jan 2027 (Claude Opus 5.5, read-only, no web), on Lemma Q.3, the IDEAS-FABLE9 checks and I1.**
- Verdicts:
  - Q.3 HOLDS, and "PROVED, but vacuous" is right for Q.1 and Q.2. Q.3 uses no GCH, and vertex 0 is handled.
  - B2 and A3(b) HOLD.
  - B1 HOLDS WITH FIX ("with label k"; GCH in the count; the correct reason why Q.3 does not apply).
  - I7 HOLDS WITH FIX. The one-W-to-η-windows step was a gap; the referee supplied the c* argument, now Lemma Q.4,
    which also implies Q.3.
  - I1 HOLDS at the SKETCH level, with the caveats listed.
  - §0 HOLDS. §3A's "λ sets" claim now cites Q.4, and the *Meaning* paragraph is corrected.
- All fixes applied. The (PW_n) consequence under B1 is the referee's B1 remark, applied to B1's own scheme.

**Blind referee, third session (1 Jan 2027, about 13:05 CET; Claude Opus, read-only, no web; file paths and attack
points only), on §3B.**
- 3B.1: HOLDS. Corollary W.1: HOLDS. Remark W.2: the labels are fair.
- Proposition W: HOLDS, in both directions, including equal n-heights. Citations extended: LIT-ρ (a), (2.5), the
  proof of Theorem B, and p1175e 8.2. Applied.
- Theorem U: HOLDS. Online and offline coincide because the rows are fixed. The citation is now Cor M.1's game,
  not Theorem M. Applied.
- Near-necessity: HOLDS WITH FIX. The missing third case (empty windows, removable by Opponent via z_a(0, 0) and a
  private row-0 label) is added. §0 now says "agreement" instead of "window". Applied.
- Lemma Γ (a), (b), (c): HOLD.
- Absorption: HOLDS.
  - The referee read an earlier wording. Its fix is in the current text: χ(Γ_n) ≥ χ(G^{(n)}) is immediate, and
    χ(G^{(n)}) ≥ ℵ_n for n ≥ 2 follows from NOTK R_{n−1}(b) (the referee's observation, now in (ii)).
  - Items (i) and (iii) were written after the referee's reading and are self-checked only. Both are short: (i) is a
    label refinement, and (iii) is the product colouring plus GCH.
- Labels: "What (UC) asks of a capture" is now SKETCH. The verdict now says (UC) is sufficient, and necessary only
  modulo level ≥ n + 2, empty windows and υ ≠ 0. Applied.
- The "Why the two obvious repairs fail" bullet was written after the referee and is labelled SKETCH.
- No counterexample to any PROVED item.

**Second blind referee, third session (1 Jan 2027, about 13:12–13:23 CET; Claude Opus, read-only, no web), on the
later parts of §3B.3.**
- "What (UC) asks of a capture": HOLDS WITH FIX.
  - The recurrence is already in LABEL's bookkeeping, and OPP2 Theorem O5 (refereed) proves it.
  - The ρ-bound now uses ρ(x_ν, α) ≤ ρ(w_{ν+1}, α) < ω_{m+1}.
  - Added: κ is captured in every block m ≥ max(1, n(κ)).
  - The citation is now LABEL Lemma 3.1 and OPP2 O4, not OPP Obs 3.2. Applied.
- Absorption (i): HOLDS. (iii): HOLDS. (ii): HOLDS WITH FIX.
  - The bound χ(Γ_n) ≥ ℵ_n is right.
  - "Absorbing n pushes the capture up a block" was wrong, since ℵ_n labels fit below ω_n. It is replaced by "each κ
    is captured in every block m ≥ n(κ), and finite absorption removes finitely many", now labelled HEURISTIC.
  - Applied.
- "The missing principle": OPEN is fair. The HOPE (prescribed tops Θ_n with a common part S of the Γ_n(θ)) FAILS:
  S ∩ Θ_n = ∅, and Opponent absorbs 1_{Θ_n}. It is withdrawn, and the empty "Lemma Γ(a) limits Θ" bullet is removed.
  Applied.
- "Why the two obvious repairs fail": both kills HOLD as SKETCH. The conclusion is now HEURISTIC. The referee's U²
  trick is added: self-witnessing can force h_x(n) ≠ χ(n), but not Γ_n-adjacency. Applied.
- Promises: (a) HOLDS, (b) HOLDS, (c) relabelled as an unchecked requirement. The missing obstacles (d) (equal
  heights, resolved by U²) and (e) (labels reading the generic; promises must be selective) are added. Applied.
- No PROVED item fails.
- Written after this referee: the "Relation to OPP2 Theorem O5" bullet. It is immediate from Proposition W plus the
  irreflexivity of Γ_n, is self-checked, and is covered by the final referee below if one is run.

**Third blind referee, third session (1 Jan 2027, about 13:27–13:33 CET; Claude Opus, read-only, no web), on the
O5 relation, the U² integration, absorption (ii) and label consistency.**
- Relation to O5: HOLDS WITH FIX. The equivalence is exact for agreements (Φ). For realisation windows only one
  direction holds: edges with empty windows. Reworded. Applied.
- "What (UC) asks" and the U² trick: HOLD WITH FIX (wording).
  - "exactly" is now "would follow from".
  - The citation for "χ(m) is fixed" is now LABEL's Heights paragraph and Lemma 4.3(c).
  - The U² hypotheses (n ≥ max(1, n(κ)), the joint staircase in x, no maximum of M′^{(n)} ∩ ω_{n+1}) are stated.
  - Applied.
- Absorption (ii): HOLDS. The nit on coding is applied.
- Consistency: HOLDS WITH FIX.
  - The legend now includes HEURISTIC and OPEN.
  - §0 says "suggest", with labels, and "H-edge".
  - Table rows are split (absorption PROVED versus its HEURISTIC conclusion; promises (b)), the stale Obs 3.7 row
    is updated, and rows for "Answer to (2)" and "What (UC) asks" are added.
  - Applied.
- KC.md §0 agrees with §5A on every point.
- Written after this referee, as a comparison of definitions only: the "Relation to PCF.md" bullet (coordinator's
  13:33 input).

**Blind referee, fourth session** (1 Jan 2027, about 15:34–15:47 CET; Claude Opus, read-only, no web). It was
given file paths and attack points, not conclusions, and checked every PROVED item of §3C against [F], [G], [O3],
[U] and [F11]. No step fails. No circularity was found. [Sh922], LIT-ρ and Def 5.0 are used within their
hypotheses.
- Lemma 3C.1 (a), (b): HOLDS. Nit applied: Inc is written as a set of coordinates. The upper-part check is also in
  [G] 8.9 (a).
- Lemma 3C.2 (a)–(e): HOLD. (f): HOLDS WITH FIX, and the fix is applied: ⊴-increasing is now defined pairwise.
- Corollary 3C.2′: HOLDS WITH FIX. The "old part" wording is applied: coherence holds for c < w_ν and for
  coordinates over vertices < w_ν.
- Lemma 3C.3 (a), (b), (c), (e): HOLD. The height direction in (e) was checked.
- Lemma 3C.3 (d): HOLDS WITH FIX (F1), applied. F4's later kills can change τ_α below w_ν, so the exact window is
  not determined at stage ν. It is replaced by the τ-free window M̂(x), and (IK) alone suffices for ⊴-arms.
- Theorem 3C.4: HOLDS WITH FIX, applied.
  - F2: ċ, u̇, ⟨T_a⟩ and the ◇-sequences are now in the SCP parameter.
  - The Scope bullet on late θ* is corrected.
  - The window form now uses M̂ and a ◇-guessed seed. I found the seed issue myself before the verdict (the
    d-values at the top are names); the referee's F1 and F4 cover the rest.
- Prop 3C.5 (b): HOLDS. (e): HOLDS WITH FIX (F3), applied. An explicit labelling now makes the failure of
  monotonicity a real counterexample.
- Remark 3C.6: HOLDS.
- §3C.7:
  - (a): HOLDS WITH FIX (F4), applied. Verbatim for the full-domain form. For the window form, use M̂ and a guessed
    seed over P_{≤m} ∪ ν.
  - (c): the Fodor count HOLDS. The Use paragraph HOLDS WITH FIX (F5), applied: b(ν) > ν is required at every
    capture stage. The referee's counterexample is b(ν) = sup(C ∩ (ν + 1)).
  - (d): HOLDS WITH FIX, applied: "every ν" now reads "every limit ν".
  - (e): HOLDS.
- Summary line in 3C.0: the caveat "full-domain matching only" is added to the extension of 8.14 (b).
- Written after this referee: 3C.7 (d), the min-form kill, and §3C.8. Both were checked by referee 2 (below).

**Blind referee 2, fourth session** (1 Jan 2027, about 16:00–16:08 CET; Claude Opus, read-only, no web). It checked
§3C.8 (a), (b) in their current form, the 3C.7 (d) min-form kill, and the SKETCH 3C.8 (c) for false claims.
- 3C.8 (a): HOLDS WITH FIX (label), applied. The "at most two values" depends on F4's (Sp), so the label is now
  PROVED modulo (Sp), and PROVED for ⊴-arms. The referee's variant (τ′_α ≡ 0) is added.
- 3C.8 (b), pinning: HOLDS WITH a trivial FIX, applied. Vertex 0 gets a private label (Lemma 3.5's trick), and the
  A-game is stated with the same targets and η-valued labels. Dropping (H) was confirmed honest.
- 3C.7 (d), min-form kill: HOLDS for the literal min-form. The conclusion "must use the ⊴-form" is not proved, because
  two-step min-chains escape. Weakened, and the Opponent's repair (folding the otp sequence along the min-chain) is
  recorded.
- 3C.8 (c): three claims stated as fact were false as written. All are corrected:
  - ρ(x_μ, w_{μ+1}) = max(μ + 1, ρ(w_μ, x_μ)), not μ + 1;
  - ⊴-upper bounds exist only for a fresh sup;
  - the order-type bound needs successor tails of otp < ω_{m+1}.

  The new successor ladder breaks 3C.3's assumption min C_{w_{ν+1}} = x_ν; this is noted as a cost.

**Blind referee 3, fifth session** (Claude Opus, read-only, no web; about 16:57–17:09 CET; recorded viernes,  1 de enero de 2027, 17:07:07 CET) on §3D.
Nothing fails.
- Lemma 3D.1: HOLDS.
- Proposition 3D.2 (a)–(d): HOLDS. (b) should cite x <_{j+1} α ⇒ h_x(j+1) < χ(j+1) (SINGULAR (a)) for the
  N-point step; added. The first part of (b) does not use x < α; restated.
- 3D.2 (e): HOLDS WITH FIX: add "x < α"; applied.
- *Scope:* the proof uses SCP's block-B_0 internals, which W_η lacks ([G] 8.15 (a)). So 3D.2 and 3D.2′ hold for the
  L[K] fusions only. A scope note was added.
- Weak-form remark: HOLDS WITH FIX. It still uses (a), so the wording is now "does not use steps 2 and 5", and
  ν > max(μ_j, ζ_0 + 1) is required. Applied.
- ℓ is a legitimate labelling (ℵ_2 values, no R-data, in L[K][G_P]).
- Corollary 3D.2′:
  - (a) HOLDS, presupposing (Stat); this is now noted.
  - (b) HOLDS.
  - (c) HOLDS WITH FIX: ν ∈ B_m, m ≥ 1; applied.
  - (d) HOLDS.
- Theorem 3D.3: HOLDS modulo its stated inputs. The ◇-guess of the final values involves no circularity.
- 3D.4 (a) and the computation in 3D.4 (b): HOLD. The cosmetic index fix d^{m+1}_{min(β,θ*)} is applied.
- 3D.6 bullet: HOLDS. The value count is corrected to ℵ_2 · 2 · (ω + 1).
- 3D.5 labelling: "the list is exact" overclaimed. It now reads: sufficient for the route, with necessity PROVED
  only for the A-game part. "Parity-cone liveness is needed" now reads "(Sp) or parity-cone liveness".
- Stale labels in §3C.0 and §4 are updated.

**Blind referee A, sixth session** (Claude Opus, read-only, no web; about 17:30–17:41 CET; recorded viernes,  1 de enero de 2027, 17:43:46 CET) on
3E.1–3E.3. Nothing fails.
- Lemma 3E.1 (Stat): CORRECT.
  - It checked well-definedness (Solovay pieces, B*_m of type ω_{m+1}, o_m(ν) ≤ ν, the triple count).
  - Item (i) suffices for the heights. The regularity argument is unchanged, since ι_m, the partition and o_m are
    definable from ◁.
  - Colour tasks at cof-ω limit stages are legitimate.
  - Fix (label): add LABEL 4.3 (b), Lemma 8.8.0 (c) and [Sh922] with GCH. Applied.
- Lemma 3E.2 (Sp): CORRECT WITH FIXES.
  - (a)–(f) were checked, including the kill at ζ = s_x, and the case in which the F4 value and the (IK) value come
    from the same arm.
  - Fix 1: "x_ν ∈ dom p_{ν+1} with all its data" holds for the (m, k, β)-clause (Corollary 8.8′), not for LABEL's
    (n, k)-clause arms. Cap_m is now restricted to the (m, k, β)-clause and its ◇-variant, with the alternative
    noted. The same remark is added for 3C.3 (a).
  - Fix 2 (label): add F3, 3E.1, (IK) and Fodor in V*. Applied.
  - The stale SKETCH labels in 3C.0, 3C.4, 3D.2′ (a) and 3D.5 (R0) are updated.
- Proposition 3E.3: CORRECT WITH FIXES.
  - (c) was checked item by item against TOWER 4.3's proof, and all of it holds.
  - Fixes, all applied:
    - cite Lemma 8.8.0 (c) over W_η for 3E.1 (iv) and 3E.2 (f);
    - f ∈ M^{(1)} by M^{(1)} ≺ H(Θ)^V;
    - p_{ν_0} ∈ M′^{(1)} by 8.15 (b), because the level-0 colour tasks are dropped;
    - (d)'s mention of the level tags is made conditional on 3E.4.

**Blind referee B, sixth session** (Claude Opus, read-only, no web; about 17:39–17:51 CET; recorded viernes,  1 de enero de 2027, 18:01:01 CET) on
3E.4–3E.7.
- 3E.4 (a), (b): CORRECT. 3E.4 (c): CORRECT WITH FIXES, all applied:
  - lev(c, α) ≤ 1;
  - the count line for (W);
  - the triple decoder;
  - the tags are values within 2B.1's scope.
- Lemma 3E.4′: CORRECT.
- 3E.5 (a): CORRECT WITH FIXES, applied:
  - D ⊆ C_m;
  - the claims are for arms with π_m(x) ∈ D;
  - cite [G] 8.24A–B, not [F13] I4.
- **3E.5 (b): GAP for first coordinates.** The rows must serve every star level at once, so the matrix tag
  ⟨z^{(m)}(κ(c)) : m ≥ i⟩ is not a natural number. Copied vertices are fine. **Resolved in 3E.8** by the κ̂-tag,
  which reads Φ^κ(v) at an absolute coordinate and needs no level. 3E.5 (b) is marked superseded.
- 3E.5 (c): CORRECT WITH FIXES (ν ∈ C_m; blocks < m via the fold of 8.24F), applied.
- Lemma 3E.5′: CORRECT WITH FIXES, applied:
  - the ladder of attached tops;
  - stability at (r′_ξ, y_ξ);
  - the successor bound;
  - the P^η × R^η version.

  The HEURISTIC label on "Bearing" is fair. "Uniform" is now defined.
- 3E.6 (a): CORRECT, with the Hedetniemi attribution fixed. (b): CORRECT. (c): the count is CORRECT, with the
  pointwise Σ-requirement added. The timing is fair.
- 3E.7 overstated in five places. 3E.7 is withdrawn, and 3E.9 replaces it with the corrections listed there.

**Blind referee C, sixth session** (Claude Opus, read-only, no web; about 17:47–17:55 CET; recorded viernes,  1 de enero de 2027, 18:01:01 CET) on
Proposition 3E.5″ and its sequel.
- (a): CORRECT, for both ψ-forms and for ρ̄. ρ̄(w_ν, x) < ω_m follows from the proof of [F] 4.1 (iii).
- (b): CORRECT WITH FIXES, applied:
  - Res ⊆ w_ν is stated explicitly;
  - x = x_ν for the second sentence;
  - the modulo list is inherited;
  - blocks < m go through the fold.
- (c): CORRECT. In W_η, ρ(y*_m, α_0) = m − 1, and the bound ≤ m still holds.
- Reduction: CORRECT WITH FIXES, applied:
  - the notation ⊑_m;
  - the stable triple takes t*_m's place in the staircase;
  - limit stages only.
- Two overclaims, both corrected:
  - (Cap_{<m}) gives (Clean^{m+1}_m) only with the pattern part of LIVE^ex. In 8.24H's framework the pattern is in
    the task.
  - "3D.2 does not exclude this cone" is false at m = 1, and it now says so. Row takes m ≥ 2.
- Capacity: fair as a remark, with the corrected reason for "shrinking" (initial segments are countably chromatic)
  and the |pred_m(z)| ≤ ℵ_m argument added.

**Blind referee D, sixth session** (Claude Opus, read-only, no web; about 18:00–18:10 CET; recorded viernes,  1 de enero de 2027, 18:12:20 CET) on
§3E.8 (3E.8A–3E.8G and the consequences). **No failing step.**
- 3E.8A, 3E.8B, 3E.8D: CORRECT.
  - Nits applied: i = 0 with the same proof as [F] 4.1; the 4-tuple code is injective.
  - Nits noted: pinning now means that the old first components agree; a self-read is inverted with
    pred_i(v) ∪ {v}; the ψ-clause of Clean^κ is redundant given the chain clause.
- 3E.8E: CORRECT WITH FIXES. All applied:
  - joint (Clean^κ_m) in one fusion;
  - lev and κ̂ are definable within [EHF] 2B.1's scope, which is now in the label;
  - the other endpoints are dead;
  - 8.24H's step (4);
  - 8.24H* is also covered.
- 3E.8F: CORRECT WITH FIXES. All applied:
  - the tolerance sentence is rewritten;
  - "the converse fails" is weakened to "not shown";
  - 11.3 fold points: position 0 jumps to P_1. Folds in the style of 11.5 at other positions are critical for all
    but ℵ_m arms;
  - the cross-read of a critical node read from block j ≥ m + 3 is of block-(j−1) values, and 3E.8B (ii) does not
    apply there.
- 3E.8G (a): CORRECT. The ρ-form is now used for first coordinates.
- 3E.8G (b): CORRECT WITH FIX, applied. The ρ-set for first coordinates is added. The "shared" sentence is rephrased:
  each stage has one arm, and the sharing is with arms at later limit stages.
- Consequences: label fixes applied.
  - The private kill imports 3C.3's τ and (IK), which are proved for [G] §8.8's fusion, not for 8.25B's. So it is
    SKETCH there; 3E.11 addresses this.
  - The capacity remark is labelled a remark.

**Blind referee E, sixth session** (Claude Opus, read-only, no web; about 18:10–18:19 CET; recorded viernes,  1 de enero de 2027, 18:19:26 CET) on
§3E.10. **No item FAILS.**
- 3E.10A: CORRECT WITH FIXES. All applied:
  - (C1) is conditional on J¹ ≠ ∅, here and in [G] 8.25D;
  - the target at the height point is e(v) = 0;
  - chains reach only P_1;
  - (b) needs the same block;
  - (c) states lev(x, α) = m + 1;
  - "no argument from the walk inequalities" is weakened to "8.2's route and LIT-ρ (b), (c) give nothing".
  - (d) OPEN is fair.
- 3E.10B: CORRECT WITH FIXES, with the conclusion standing. All applied:
  - "level ≤ 1" holds only for the P_0 ∪ P_1 half under the natural convention. The block half is treated
    separately; j = m + 1 is critical.
  - "Chains never reach P_0 ∪ P_1 at two points" is false as written. It is replaced by "chains coincide up to the
    first critical standard step".
  - "Not constant" now rests on the F^{j−2}-tags, since σ^j ≡ 0 when π_j = 0.
  - The κ̂-rows make the points harmless; they do not repair (C1) or (C2). J6's tag is ⟨0⟩ at level 0.
- 3E.10C: CORRECT WITH FIXES. All applied:
  - the list of fusion-side inputs now includes the B_pre function tasks with Raise, [COF] 6.5 (b), (c), and the
    arms' w_ν <_{m+1} x_ν with lev = m + 1;
  - "no task acts at B_pre" is corrected, since function tasks act there;
  - h_α(i) = χ(i) is a fusion fact;
  - [COF] 6.5 and 10.3 are added to the label;
  - the "Inc* ≠ ∅" consequence is stated for type names that fold ℓ.

**Blind referee F, sixth session** (Claude Opus, read-only, no web; about 18:19–18:27 CET; recorded viernes,  1 de enero de 2027, 18:26:28 CET) on
§3E.11. **No failing step.**
- 3E.11A, B: CORRECT, with nits. Applied:
  - the index set of R's entry;
  - the π_m-component;
  - V* = W_η[P^η × R^{η,τ}];
  - the (L) order;
  - colour-task stages in Ar are harmless.
- 3E.11C: CORRECT WITH FIXES. Applied:
  - the recursive decoder q_j, for A^{κτ} ⊆ A^κ;
  - 3E.8D (c) reads the level and T-components too;
  - the 5-code is injective.
- 3E.11D: CORRECT WITH FIXES. Applied:
  - the hypothesis (x, α) ∈ T^M;
  - "decided by r" is refined, since the d^j are not decided and the contradiction is derived in every generic
    extension;
  - the modulo list is completed.
- 3E.11E: CORRECT WITH FIXES. Applied:
  - the label is now "implications PROVED; hypotheses OPEN";
  - 3E.8G (b) and [F] 4.1 (iii) are cited, and 3E.8G (b)'s transfer is noted;
  - ∩ D_m in (L);
  - the name (Cap^{joint}_{<m}) is used throughout;
  - the type name is renamed ϑ̇.

**Blind referee G, sixth session** (Claude Opus, read-only, no web; about 18:31–18:40 CET; recorded viernes,  1 de enero de 2027, 18:39:38 CET) on
§3F. **No failing step.**
- 3F.1: CORRECT. Nits applied: the first link is 8.8 (E); the label cites 6.5 (ii) and the attach at p_0.
- 3F.2: CORRECT WITH FIXES. The list of <_{m+1} uses is complete, and each use survives with <_m. Fixes applied:
  - task membership in M′^{(m+1)} for pattern-carrying tasks (ordinal indexing or elementarity);
  - the Raise bound is renamed h;
  - the ĝ/g* remark is corrected.
- "Where the capture leaves ⊑_m": CORRECT in the hedged version, since failure is possible but not forced.
  - Nits applied: cite LIT-ρ (b); 8.25B's own tasks also capture with <_{m+1}.
  - The Fix is harmless; the ω·π⁻¹ ≥ ξ remark is added.
- 3F.3: CORRECT. Added the lifting and the return of stability, y_t = γ_{q_t}, and the closure of R^{η,τ}.
- Consequence: slightly overstated. It is now labelled conditional and stated for the selected task. The
  applicability of 3E.11D to L1's fusion is checked.

**Blind referee H, seventh session** (Claude Opus, read-only, no web; about 19:16–19:28 CET; recorded viernes,  1 de enero de 2027, 19:29:20 CET) on §3G.
**No failing step.**
- (W1)–(W3), Prop 3G.1: HOLDS. Nits applied:
  - (W3) states only ⊇ (the equality needs LIT-ρ (c) and is not used);
  - 3G.1 (c) reads k ≥ s_n + ω_1;
  - 3G.0 now says the shift occurs when X_{m+1}(x) ∩ (w_ν, x) ≠ ∅.
- Lemma 3G.3: HOLDS WITH FIX. Fixes applied:
  - the label adds (M1), (M3) at ℵ_m for m ∈ I (scope);
  - the remark that the codes of blocks ≥ m + 2 are ≥ ω_{m+1}, so node chains end in P_m.
- Theorem 3G.4: HOLDS. Fixes applied:
  - lev(x, α) = m + 1 is in the statement;
  - Clean^W's first clause requires the endpoint to lie in A^W ∩ (P_pre ∪ P_{≤m});
  - P_m endpoints are E-typed only if b_m(q) ∈ D_{π_m(v)};
  - the dom p^R_ν ⊆ w_ν invariant is cited.
- Corollary 3G.5: HOLDS as implications. Fixes applied:
  - (M4)-canonicity for the new addresses and the I-tag;
  - m(v) := min{m ∈ I : m ≥ n_0 + 1}, for the labels < ω_{m−1} of (In1);
  - 3G.0 says "PROVED modulo 3G.6's scope items".
- (St) row and the Residue 2 Remark: HOLDS. The Remark now gives the cardinality reason, the m-independence of the
  tag and the cofinality of I, and is labelled "for the stated class only".
- 3G.8 (ii): the claim at non-fixed ℵ_δ is now a Conjecture (SKETCH), since N2 is a SKETCH and only fixed points
  were checked.

**Referee I** (§3H; blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, eighth session). Nothing FALSE, no GAP.
Verdicts: Lemma 3H.1 CORRECT WITH FIX; Lemma 3H.2 CORRECT WITH FIX; Construction 3H.4 (c) CORRECT WITH FIX; Prop 3H.5
and Thm 3H.6 CORRECT WITH FIX; Cor 3H.7 CORRECT WITH FIX; labels CORRECT WITH FIX (minor overclaims). It confirmed
that nothing specific to ℵ_ω is used silently: (St) is bounded by cardinality, every m ∈ I is a successor with
m − 1 ∈ J*, the count rests on injectivity via (D1) whatever the number of blocks, and only the I-tag in ω × 2 is
needed. Fixes, all applied:
- 3H.1: (e) cites both clauses of Clean^W (as 3E.8D (c)); (d) adds ψ-addresses into Z; (c) adds m − 1 ≥ s_0 + 1 and
  h′_v(m − 1) < ω_m; the port-note answer says "not read in any block ≥ m + 1".
- 3H.2 (c): V* is not an intermediate model of the P^η-slot 𝔻4, but has W_η's cardinals; only W_η is used.
- 3H.4 (c): α_0's ladder stated ([COF] 6.4 at sup J); "λ < m limit"; the zero links are those inside a level and
  into a successor level (links into a limit start are not 0 and not needed).
- 3H.5: T^I membership cites 3G.2's definition. 3H.6 (4): w_ν ⊴ α and w_ν < x < w_{ν+1} ([COF] 6.5 (ii)) added;
  (2): κ is decided first, then f*, p* for m = m(κ).
- 3H.7: the slot's R^η uses the same J* as R^{η,τ} (the splitting needs equal index sets).
- Labels: 3H.0 records the referee and labels Cor 3H.7; "8.26A, 8.26B, 8.26D" (8.26C is not an input); 3H.8 adds
  [COF] 6.4–6.5, LIT-ρ, [T] 2.2 / [FR2] D.5 (b), README Lemma 3.4 and Theorem 7.11; 3H.9's (M1)–(M4) row reads
  "PROVED modulo 2F.1's inputs read at θ".

**[OPP11]** (adversary of §3G, referee round 17; OPP11.md). §3G HOLDS WITH FIXES, wording only, no label
changes. Applied in §3G: F1 (3G.3 (b): 12.9's allocation sends a code in [ω_j, ω_{j+1}) to P_{j′} with j′ ≥ j, Lemma
11.1; the conclusion stands); F2 (3G.5 (a): the address pair (addr_v(c), addr_v(ξ)) and 8.24G's first bullet, Lemma
11.4); F3 (3G.2: a recipe for I in every design); F4 (3G.5 (c), 3G.6: the profile of P^η × R^{η,τ} is Lemma 11.3). Also
recorded: Remark 11.5 (τ′ is redundant) under 3G.4, and Lemma 11.2 (raised starts are invisible to the model side)
under 3G.6 and in 3I.2.

**Referee J** (§3I; blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, ninth session). Nothing FALSE at the level
of theorems, no GAP breaking the argument. Verdicts: Theorem 3I.1, 3I.2, Lemma 3I.3, Statement 3I.5 and 3I.6 CORRECT
WITH FIX; 3I.4's SKETCH label appropriate, with its claims narrowed. Fixes, all applied:
- 3I.1: (b) in general is Lemma 3I.3 with J_1 = J_η, J_2 the chain's J*; README's [2, ω) is §14's; the 3I.0 label
  now names Theorem 7.11 and Lemma 3I.3; S2–S4's current status (PORT §Q, GUESS §10, GUESS 10.5 (a)).
- 3I.2: (K1′) the base is not unique even at ℵ_ω; new (K3), EHFULL 2F.2's "the port needs R^η in the slot" holds
  only for the LH^glob form; only the design and the star set are L-definable.
- 3I.3: V*'s closure step added; the false remark on trivial factors replaced (E always contains τ); label cites
  [EH] 2F.1 (d) for general J_1.
- 3I.4: offered for S2 and the 8.26A–B part of S3 only, with P.1 (c) for the counts; now a cross-check.
- 3I.5: option (B) is a variant 𝔻^{ω_1}_B; B.6′ has P5-2; Theorem 7.11 at cf ω needs only [G5] §§4–7; (T2)'s ℵ_ω
  part needs B.4 re-run and B.6 (d) fails; (T4) is unwritten.
- 3I.6: Referees 1–17.

**[OPP12]** (adversary of §3H, referee round 18; relayed by the coordinator, 1 Jan 2027, about 20:20). Nothing fails:
3H.1–3H.7 HOLD ((St) at η, (Cap^{sel}) via 8.26D, the Row win, both slots of 3H.7). One nit, R1: 3H.1's last bullet
said that every pattern slot has countably many entries; P_v(t) has ≤ ℵ_{m−1} entries ([EH] 2F.3, (S2)). The
conclusion is unchanged (the contents number ≤ ℵ_m^{ℵ_{m−1}} = ℵ_m). Wording fixed in 3H.1.

**Referee K** (§3J; blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 20:33–20:44, on §3J as frozen at
20:32). No use of the ground outside the hypotheses of 3J.2, no mathematical error, and no gap that breaks the
argument. The referee sampled 14 table entries against the sources, and all were consistent. Verdicts: 3J.1, 3J.2, 3J.4
and 3J.5 CORRECT WITH FIX; 3J.3 CORRECT. Fixes, all applied:
- (W3°)_δ: Θ′ must be large enough (H(Θ′) ∋ X^τ, the names and the witnesses). Θ is a large regular cardinal, since
  [T] Setting 4.0 does not define it. In 3J.1, (W3)_δ gives (W3°)_δ by restriction, so B′.4 needs no wording change;
  the ◁ items go to [FR] §1, §5.3, [PO] §1 and [G] 10.5 (c) (3J.5).
- (W5°)_δ: B.9's row format D_β = β × ω_m → E* ⊆ ω is restored.
- 3J.1's setting: B′.4's current label and P7-1's verdict.
- The V[K] table: [COF] 10.5–10.6 and Cor 6.8 (b) with a base added, and also [R] Prop W and [F] 9.6's bookkeeping.
- (W2°)_δ: clause (d) is also used for the ◁-least capture witnesses.
- Two flags carried over to η, neither a new hypothesis: F3, the local choice of the d^b_ζ; and F5's first half, that
  H_m, b_m, z^{(m)} and the fold coding lie in [G] 10.5 (c)'s 𝐱.
- 3J.2's label: the inherited ℵ_ω items were classified by transfer from B.9, not re-walked.
- 3J.3: the "Closure in V*" row has a supplier different from 3I.3's, and it is valid.
- 3J.4: the README citation is replaced by 3H.0's bullet (the README line was removed after about 20:15); EHFULL
  line numbers updated; 13.17 is cited in three places in §3H, not two, all as proof texts.
- 3J.5: a sentence on [LIT-CF] added (Q.2's and (X3)'s README 3.4, and [EH] 2F.1's class tail, are all replaced in
  𝔻^{ω_1}).

