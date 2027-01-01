# #1175 at κ = ℵ1, idea round 15: (Cap^{joint}_{<m}), the final tagged rows, and the shared old layer (IDEAS-FABLE15)

## STATUS
- Started: viernes, 1 de enero de 2027, 18:03:38 CET. Closing stamp at the end of the file.
- Re-aimed three times by the coordinator while working (18:15–18:25):
  - the residue after tags is exactly the shared old layer;
  - J7 is closed (3D.2 holds in W_η), and J5 does not touch the κ̂-rows;
  - (IK) is proved (REPLY 3E.11D, referee running), so the one residual hypothesis is (Cap^{joint}_{<m}).

  This file is organised around (Cap^{joint}_{<m}).
- Read: IDEAS-FABLE14; ADG §11 (all, with 11.8–11.9); GUESS 8.8 (proof), 8.11, 8.21E–F, 8.24 (all), 8.25 (all);
  REPLY 3D.1–3D.2′, 3E.4–3E.9; EHFULL Cor 2.6, §2A (statement), §2C (headers only); OPP5 Prop S and Lemma L
  (statements and proofs), Z3–Z5 (statements in the summary only).
- Not read: [FR] F.4's proof, [F] Lemma 5.6 (F1_m) in the original, REPLY 3C.2–3C.3 and 3E.11, OPP6, OPP7, TOWER.
  Where an idea depends on them, it says so.
- Web searches: 0 of 8. No code. Nothing here is refereed.
- Labels: PROVED-HERE (complete short argument, modulo the cited statements as written in our files), SKETCH, HOPE,
  KILLED.
- Main findings.
  1. **L1 (SKETCH, the main item): the circularity in (Cap_{<m}) has a fixed point.** REPLY 3E.8H stops at "θ*_m
     must be chosen from the <_m-sets 𝒜^{<m}(β), which are not stable". Build a ⊑_m-decreasing system of triples
     ⟨t_θ : θ < ω_{m+1}⟩ with t_θ stable only for the ℵ_m maps indexed by θ itself, and apply (M2)'s choice to the
     *diagonal* family 𝒜(θ) := 𝒜_{t_θ}(θ). Heredity carries the arm's membership from t_β to t_{θ*}. The bound
     |pred_m(z)| ≤ ℵ_m is respected: the system has no lower bound and needs none, because the fusion starts at
     t_{θ*}. The new input is a limit lemma for <_m-chains of length < ω_{m+1} with □_{ℵ_m}-guided ladders.
  2. L2: the final rows are REPLY's Φ^{κτ} (κ̂-rows with (IK) anti-tags). Two changes to the bookkeeping are
     needed for L1: star level ≥ n_0 + 1, and the fold moved from the label into the task index. Counts checked.
  3. L3 (PROVED-HERE, fallback only): self-indexed tags. With the full F^m format at the coordinate π_m(c), the
     free value of the *point* c, agreement at c forces π_m(c) < min(β, θ*) and b_m(π_m c) ∈ J. With level tags,
     one map serves critical first coordinates and critical nodes, so ADG 11.8's "zone (iii) is not handled" is
     lifted. But the fibres are decided by old witnesses, so this does not clean the shared layer ((Res^{joint})).
  4. L4 (KILLED): relay reading through reference nodes. It makes every old point coherent, but slots become
     multi-valued, and the Opponent can force collisions.
  5. L5: the Opponent side. On the shared old layer everything is "one cardinal short" (critical set ℵ_m against
     a pattern capacity of ℵ_{m−1} per point of J). If L1 holds, no label of level ≤ m − 1 keeps arms out of the
     <_m-cone, and the Opponent loses this zone.
- One error of mine caught while working: I first believed that in Δ′ one of ρ(c, x), ρ(c, α) equals ρ(x, α).
  That needs a third triangle inequality, which ρ does not have. Nothing below uses it.

Notation. As in GUESS 8.24–8.25 and REPLY 3E.8. θ = ℵ_m. ⊑_m is the triple order refined by <_m (REPLY 3E.5″):
(q′, y′, g′) ⊑_m (q, y, g) iff q′ ≤ q, g′ ≥ g and y ≤_m y′. fold_m(v) and P_v are 8.24F's, with REPLY 3E.8E's
addr*.

---

## L1 (Task 1, (Cap^{joint}_{<m})). A diagonal system of stable triples. [SKETCH; the combinatorial core PROVED-HERE modulo the inputs]

**Inputs.**
- (In1) *Chain method along <_m.* For a triple t and ≤ ℵ_m ⊑_m-monotone maps into P(ω_{m−1}), some t′ ⊑_m t is
  stable for all of them, with ρ(y_t, y_{t′}) = 0. This is GUESS 8.8 (A)–(E) run with ω_m in place of ω_{m+1}
  and the all-earlier-tops ladder: tp(E ∩ y_ξ) = ξ < ω_m. REPLY 3E.8G states the same capacity. [Not rewritten
  here.]
- (In2) *(Sq-F1_m), the new input.* Let ⟨D_θ : θ < ω_{m+1} limit⟩ be a □_{ℵ_m}-sequence in W_η (D_θ club in θ,
  otp ≤ ω_m, coherent; add 0 to each). Let ⟨(q_ξ, b_ξ, g_ξ) : ξ < θ⟩ be ⊑_m-decreasing and continuous at limits,
  with C_{b_ζ} = {b_ξ : ξ ∈ D_ζ} at earlier limits ζ. Then the union, with new top b_θ = sup b_ξ and
  C_{b_θ} = {b_ξ : ξ ∈ D_θ}, is a condition and a ⊑_m-lower bound.
  - *Coherence:* the accumulation points of C_{b_θ} are the b_ζ with ζ ∈ acc D_θ, and D_ζ = D_θ ∩ ζ.
  - *ρ-bound:* for ξ ∈ D_θ, ρ(b_ξ, b_θ) = otp(D_θ ∩ ξ) < ω_m, because D_θ ∩ ξ is a proper initial segment of a
    set of type ≤ ω_m. For ξ ∉ D_θ, let ξ_1 = min(D_θ ∖ ξ) < θ. Then
    ρ(b_ξ, b_θ) ≤ max(ρ(b_ξ, b_{ξ_1}), otp(D_θ ∩ ξ_1)) < ω_m, by induction and LIT-ρ (b). With 0 ∈ D_θ,
    ρ(b_0, b_θ) = 0.
  - *Not checked:* F1_m's clauses (ii)–(iii) are stated for all-earlier-tops ladders, and I have not read
    [F] 5.6's proof. GUESS 8.8's remark says that proof uses only the order type of E ∩ y_ξ, which is what the
    computation above uses.
  - □_{ℵ_m} holds in L[K]. It is upward absolute to extensions that keep ℵ_m and ℵ_{m+1}, so it holds in W_η if
    𝔻4's ground has it. [p1175guess / TOWER to confirm.]
- (In3) REPLY 3E.5″ (c) and 3E.8H's "verbatim" claim: with a triple stable for the task maps in ⊑_m, GUESS 8.8's
  large-min-C cofinality argument captures every live task in the <_m-cone of each limit stage node, and the top
  lies in the <_m-cone of the stable node. [Cited. The Raise step must produce triples ⊑_m-below the stable one.
  This is the point I would have a referee look at first.]

**Maps.** Fix m ≥ 3 and only labels k < ω_{m−1}. For β ∈ C_m, J ∈ [D_β]^{<ℵ_m}, p̄: Ω(J) → ω_m and f < ω_m, let

  V_t(β, J, p̄, f) = {k < ω_{m−1} : some r ≤ q and v with y <_m v ≤ γ_r satisfy the threshold clauses and
      r ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧ Ṗ_v↾Ω(J) = p̄}.

- They are ⊑_m-monotone, as in 8.25A (a).
- For fixed β there are ℵ_m of them: ℵ_m^{<ℵ_m} sets J, ℵ_m^{|J|} patterns, ℵ_m folds (GCH, ℵ_m regular).
- For a full pattern p: Ω(D_β) → ω_m write V_t(β, p, f) for the same set with Ṗ_v = p. Then
  V_t(β, p, f) ⊆ V_t(β, J, p↾Ω(J), f) for every J.

**Construction (in W_η, at the set-up, after GUESS 8.8's staircase has given its level-m triple).** By recursion on
θ < ω_{m+1} build bound triples s_θ = (·, b_θ, ·) and triples t_θ ⊑_m s_θ:
- s_0 is the given triple; s_{θ+1} is an attach above t_θ with ρ = 0; at limits, s_θ is (In2)'s lower bound of
  ⟨s_ξ : ξ < θ⟩;
- t_θ ⊑_m s_θ is stable for the ℵ_m maps V(θ, J, p̄, f) (In1), with ρ(b_θ, y_{t_θ}) = 0. The internal nodes of
  this step lie strictly between b_θ and b_{θ+1}, so they are not accumulation points of any main ladder.

So ⟨t_θ⟩ is ⊑_m-decreasing. Its nodes form a <_m-chain of length ω_{m+1} with no upper bound in T_m. By heredity
t_θ is stable for every map with first index β ≤ θ. Put, for θ ∈ C_m,

  𝒜(θ) = {((k, f), p) : p: Ω(D_θ) → ω_m, k ∈ V_{t_θ}(θ, p, f)}.

**Proposition L1 [PROVED-HERE modulo (In1), (In2), (M1), (M2)].** There is θ* ∈ C_m such that for every
((k, f), p) ∈ 𝒜(θ*) there is β ∈ N_{H_m}(θ*) ∩ θ* ∩ C_m with

  k ∈ V_{t_{θ*}}(β, J_{βθ*}, p↾Ω(J_{βθ*}), f),

and t_{θ*} is stable for this map.

*Proof.* 𝒜 is a family in W_η with labels (k, f) < ω_m and patterns on Ω(D_θ). (M2)'s set-valued choice on C_m
gives θ* such that every ((k, f), p) ∈ 𝒜(θ*) has β ∈ N(θ*) ∩ θ* ∩ C_m and ((k, f), p′) ∈ 𝒜(β) with p′ = p on
Ω(J), J = J_{βθ*}. So

  k ∈ V_{t_β}(β, p′, f) ⊆ V_{t_β}(β, J, p′↾Ω(J), f) = V_{t_β}(β, J, p↾Ω(J), f).

By (M1), |J| < ℵ_m, so this map was stabilised at step β. Since t_{θ*} ⊑_m t_β, the value at t_{θ*} is the same,
and t_{θ*} is stable for it. ∎

**Use.** Take t*_m := t_{θ*} as the level-m triple of the staircase (version (E): θ*_m = θ* is in the set-up), and
continue the staircase for the next m′ ∈ I_c from an attach above it. The level-m tasks are

  (m, k, f, β, p̄, ι): β ∈ N(θ*) ∩ θ* ∩ C_m, p̄ a pattern on Ω(J_{βθ*}), f < ω_m, k ∈ V_{t*}(β, J_{βθ*}, p̄, f),
  ι < ω_{m+1}.

- There are ℵ_{m+1} of them, and each is stable at t*.
- At the end r′ decides κ = k̇(α), f* = fold_m(α) and p* = Ṗ_α. With m = n(κ) and (In3), (r′, α) witnesses
  ((κ, f*), p*) ∈ 𝒜(θ*).
- L1 gives β, and the task (m, κ, f*, β, p*↾Ω(J), ι) ran at ℵ_{m+1} stages with arms in the <_m-cone of w_ν.
- Each such arm has the top's label, fold and pattern on Ω(J_{βθ*}), and π_m = β.

That is (Cap_{<m}) for the tasks that 8.24H uses: ℵ_{m+1} label-κ, π_m = β arms in the <_m-cone.

**Why the known obstructions do not apply.**
- *"|pred_m(z)| ≤ ℵ_m" (REPLY 3E.5″, 3E.8G):* true, and respected. The chain has no upper bound. Only t_{θ*} is
  used, and below y_{θ*} there are ≤ ℵ_m nodes.
- *Why ℵ_m maps per step suffice:* the match is needed only on Ω(J), |J| < ℵ_m, so the restricted patterns at β
  are ℵ_m. The circularity of 3E.8H (J depends on θ*) is removed by stabilising at step β for **every** small
  J ⊆ D_β.
- *REPLY 3D.1* (order type along ⊴): the chain is a <_m-chain, not a ⊴-chain, and its ladders have type ≤ ω_m.
- *OPP5 Prop S / Lemma L:* they concern a ⪯_ρ clause (ρ-equality). The clause here is ρ(y, v) < ω_m. It is kept
  by ρ-0 attaches, and the top satisfies it (3E.5″ (c)).
- *REPLY 3D.2 and its pred_i variants:* with labels < ω_{m−1} the Opponent affords the pred_i label only for
  i ≤ m − 2. It forces ρ(c, x) ≥ ω_{m−2} at split points, which is compatible with ρ(w_ν, x) < ω_m. This is a
  second reason for the star level n_0 + 1.
- *GUESS 8.21E–F:* no top-side cleaning against a shared set is used. The shared critical set is empty in the
  <_m-cone (3E.8G (a)), and (IK) acts on private intervals only.
- *ADG 11.3, 11.5′:* fold points and copy-forced points at level ≤ m are absolute (κ̂-tags). At level m + 1 they
  would be critical, and below w_ν there are none.

**Joint form.** The construction is at the set-up, level by level. For m ∈ I_c in increasing order: first GUESS
8.8 for the ≤_m-maps ([FR]'s heights and U_m), then L1 below it. ⊑_m refines ≤_m, so the earlier stability is
kept. Consecutive nodes have ρ = 0, which is what 3E.5″ (c) needs for ρ(y*_m, α) ≤ m. So one fusion serves all
m ∈ I_c. θ*_m is fixed early, so this is version (E) only.

**Risks, in order.**
- (In3): the Raise in ⊑_m.
- (In2): the F1 variant, and □_{ℵ_m} in W_η.
- Whether [FR] 5.5's verification (H-adjacency of x_ν and α, lev = m + 1) survives the smaller cone. REPLY says
  the level does (ρ(x_ν, α) ≥ ν + 1 ≥ ω_m).

Goes to: p1175guess (it owns (Cap_{<m}); write L1 out if the inputs hold), p1175reply ((In3)), p1175opp (attack:
a label of level ≤ m − 1 that empties V^{<m} at every ⊑_m-stable triple; L1 says none exists).

## L2 (Task 2). The final rows, the refined target, and the lemma list. [the format is REPLY's; the count check PROVED-HERE]

**Rows (final form): Φ^{κτ}.** Start from the (M)-π-rows of 8.24A, with F^1 = 0 (8.25), strict "ζ < π_m(v)" in
block m + 1 and block m's copy range [0, ht_{m−1}(v)] in the pattern values ([EH] 2C; already in 8.24A/E/F/G by
GUESS 8.25.5).
- Copy clause, block j ≥ 2, ζ ≤ h_v(j−1), ξ = ξ^v_ζ, i = lev(ξ, v):
  R_j(v)(ζ) = 2·⟨R_{j−1}(v)(κ^j_v ζ), E^{j−1}_v(ζ), i, T^j_v(ζ), τ_v(j, ζ)⟩ + 1,
  with T^j_v(ζ) = Φ^κ(v)(κ̂_i(ξ)) for i ≤ j − 2 and 0 otherwise (REPLY 3E.8A), and τ_v the (IK) anti-tag.
- First component: F_v(c) = ⟨Φ(v)(ψ_v c), Φ^κ(v)(ψ_v c), i, Φ^κ(v)(κ̂_i(c)), τ′_v(c)⟩, with i = lev(c, v).
- τ_v, τ′_v are free R-data of v with values in ω. The top's values are chosen in the final condition (REPLY
  3E.11).
- J5 (my FABLE14): no fix is needed on P_0 ∪ P_1. The level tag separates unequal levels, and equal level ≤ m is
  read at κ̂. The untagged component Φ(v)(ψ_v c) stays, for the pinning fold.
- Not included: J6 / L3 tags. They are redundant if L1 holds, and they do not clean the shared layer if it fails.

I think these are the right final rows. Tags cannot do more (L5).

**Bookkeeping changes to 8.24H that L1 needs.**
- n(κ) = min{m ∈ I_c : m ≥ max(3, n_0(κ) + 1)}.
- The label in the fusion is k alone. fold_m(v) is an index of the task, and part of the "label" (k, f) in (M2).
- Tasks and stable maps as in L1; version (E).

**Target.** (Cap^{joint}_{<m}) in L1's form: for every m ∈ I_c, every task of L1's list is realised at ℵ_{m+1}
limit stages by an arm with w_ν <_m x_ν. With 3E.8G (a) and 3E.11D this gives (Clean^{κ,joint}).

**Lemmas that would finish Theorem 8.24H.**
1. (In2): (Sq-F1_m), and □_{ℵ_m} in W_η for m ∈ I_c.
2. (In1) written out (8.8 with ω_m).
3. (In3): capture in ⊑_m at t*_m, and [FR] 5.5's verification in the <_m-cone.
4. Proposition L1, refereed.
5. REPLY 3E.11D ((IK); referee running).
6. REPLY 3E.8E with the fold moved into the index: 8.24G reads (Z, Z) from f.
7. 8.25B (E) with L1's tasks; 8.19B and F.8 (b) as before.

**Counts (8.24B/E/G, Lemma 8.8).**
- Windows only shrink (3E.8B (i); the τ-components are further pairings). So 8.24B (iii), 8.9 (a) and Lemma 8.1
  hold.
- 8.24E/G: unchanged by τ, because killed points are not in A^κ, and fold and P_v read no τ-slot.
- fold: ≤ ℵ_m values (3E.8E's count), now an index. Patterns on Ω(J): ℵ_m. (M2): labels (k, f) < ω_m and pattern
  values < ω_m, both inside [EH] 2A.1.
- Stabilisation: at each step ℵ_m maps into P(ω_{m−1}) along <_m, which is the method's capacity there. The
  ≤_m-staircase of 8.25A (ℵ_{m+1} maps into P(ω_m)) is still run first for [FR]'s own sets.
- Tasks per level: ℵ_{m+1} with ι. Each lies in M′^{(m+1)}, as in 8.25B.

Goes to: p1175guess (rows and counts), p1175reply (item 3), p1175ehfull (item 6's pattern values).

## L3 (Task 1, fallback for (Res^{joint})). Self-indexed tags: one map for first coordinates and nodes. [(a), (b) PROVED-HERE; (c) is a negative remark]

- **(a)** Let q_m: λ → ω_{m+1} be any map that is the same for all vertices: a ground map, or a free R-value of
  the *point*, for example π_m(c) itself. Add to the first component at c, and to the copy value reading ξ, the
  entry F^m_v(q_m(·)) of 8.24A, **only when the level tag is m + 1**. For a level-(m+1) pair in T^M with free
  values β′ < θ′, agreement at a point of level m + 1 for both forces q_m(·) < β′ and b_m(q_m(·)) ∈ J_{β′θ′}.
  *Proof.* 8.24B (i) verbatim. Both even gives b_m(q) ∈ J. One even and one odd is separated by parity. Both odd
  is separated by the proper colouring c^m_q on the edge {β, θ} ⊆ q + 1. ∎
- **(b)** Consequences.
  - The index m is supplied by the level tag. So ADG 11.8's objection for zone (iii) ("a first-coordinate tag
    cannot carry the index m") does not apply at critical points. Critical first coordinates and critical nodes
    both lie in pred_{m+1}(x) ∖ pred_m(x), so ADG's q-tag serves both.
  - Points with q_m ≥ β′ are separated for free. Small fibres are needed only over b_m^{-1}[J].
  - This is my J6 with g_m = b_m ∘ q_m, and the residue is J6's Res.
- **(c)** Why it is only a fallback.
  - An intrinsic q_m with fibres ≤ ℵ_{m−1} on the chains is (Spec⁻_m). Fibres ≤ 1 are refuted by GUESS Cor 8.11.
    By my J3.b, "small on every ball" is the same as "small on every pred_{m+1}(v)".
  - A free q_m is decided by the old witnesses on their private intervals. Those points are the shared old layer
    of later arms, and a witness may put ℵ_m of them over one value d. If b_m(d) ∈ J, the pattern would need ℵ_m
    slots over one point of J, and (M)_θ has ℵ_{m−1}. (M) with θ⁺-valued patterns is false: take u_θ ≡ θ.
  - So tags turn the shared layer into a fibre count, and they cannot win it.

Goes to: p1175adg (it closes 11.8's zone (iii) remark). Nobody else, unless L1 fails.

## L4 (Task 1). Relay reading through reference nodes. [coherence PROVED-HERE; the route KILLED]

- Read c through ref_v(c), the least reference node above c in pred_{lev}(v) (an intrinsic property, or a free
  mark), and add Φ(v)(ψ_{ref_v(c)}(c)) to the first component. If w_ν is a reference node, every c < w_ν has the
  same reference and the same coordinate for x_ν and for α, because the chains agree below w_ν. So all old points
  become coherent, with no clause in the capture.
- Killed by multiplicity. c ↦ ψ_{ref(c)}(c) is not injective: points read through different reference nodes
  collide unless the nodes are pairwise ⊴. Old witnesses contain reference nodes that are not ⊴ α, and a label can
  demand them with a prescribed coordinate. Then ℵ_m old points share one slot, which is L3 (c)'s count again.
- A recursive "trunk" definition (keep only the reference nodes that are ⊴ all later ones) is destroyed by one
  fake node, or becomes a ⊴-cone clause of the kind 3D.1 and Lemma W forbid.

## L5 (Task 3). The Opponent on the shared old layer. [the count PROVED-HERE from cited facts; the rest conditional]

- **One cardinal.** For an arm in the <_{m+1}-cone with ρ̄(w_ν, x) ≥ ω_m, the shared critical set has size up to
  ℵ_m (3E.8G (b)). The match carries ≤ ℵ_{m−1} reply values per point of J, and |J| ≤ ℵ_{m−1}. So every device
  that keeps the <_{m+1}-cone must leave ≤ ℵ_{m−1} critical agreement points, through a map that arm and top
  compute alike. L3 (c) and L4 show that the two natural kinds of map fail, for the same reason: the old layer was
  written by earlier witnesses. I expect (Res^{joint}) to fail against a label that makes witnesses write fibres.
- **So the Opponent's sharpest line is a cone argument, not a tag argument:** a labelling with n_0 ≤ m − 1 at
  cofinally many m such that no same-label H-neighbour of a fusion top lies in the <_m-cone of its stage node (a
  level-m analogue of 3D.2 (e)). REPLY 3E.5″ guessed that such a label costs ℵ_{m+1} values.
- **If L1 holds, no such label exists** at any cost ≤ ℵ_{m−1}: L1 produces same-label arms in the <_m-cone for
  every labelling name. Then the Opponent does not beat Φ^{κτ} on Δ′ or the old layers. I have no Opponent
  argument that survives L1.
- **If (In2) or (In3) fails**, the place to attack is the Raise: thresholds g′ must be raised inside the
  <_m-cone. The candidate label compares min-C data along T_{m−2}-chains (3D.2's mechanism, cost ℵ_{m−1}).

Goes to: p1175opp.

---

## Ranked list

1. **L1** (SKETCH; core PROVED-HERE modulo (In1), (In2), (M2)): diagonal system ⟨t_θ⟩ and (M2) on 𝒜_{t_θ}(θ) give
   (Cap^{joint}_{<m}) in version (E). New input: (Sq-F1_m). → p1175guess; referee (In3) first.
2. **L2** (format and counts): final rows Φ^{κτ}; star level n_0 + 1; fold as task index; seven lemmas.
   → p1175guess, p1175reply.
3. **L5** (conditional): with L1 the Opponent has no cone label; without it, the Raise in ⊑_m is where to attack.
   → p1175opp.
4. **L3** (PROVED-HERE, fallback): self-indexed F^m-tags; zone (iii) joins zone (ii); not enough for the shared
   layer. → p1175adg.
5. **L4** (KILLED): relay reading.

## Verdict

The rows Φ^{κτ} are the right rows. Tags cannot do more: what they leave is the shared old layer, and there every
tag-based device is one cardinal short, because the layer has ℵ_m critical points written by earlier witnesses
and the match carries ℵ_{m−1} values per point of J. So the question is (Cap^{joint}_{<m}), and I think it is
true. The obstruction REPLY found is that θ* must be chosen from unstable sets. It goes away if the triples are
indexed by the free value itself: t_θ is stable for the ℵ_m maps of θ, the triples decrease along a <_m-chain of
length ω_{m+1} that is never bounded, (M2) is applied to the diagonal family, and heredity moves the arm's
membership from t_β down to t_{θ*}. The price is a limit lemma for <_m-chains longer than ω_m (ladders thinned by
a □_{ℵ_m}-sequence), a star level of n_0 + 1, and the fold carried as a task index. None of this is refereed,
and I have not read F1_m's proof or the Raise. Estimates: L1's core argument is right as stated 85%; (In2) holds
in W_η 65%; (In3) holds in ⊑_m 55%; all of L2's list closes, so Theorem 8.24H holds in 𝔻4 for Φ^{κτ}, 30%; the
Opponent wins on this zone against every fixed-row family 10%.

Closed: viernes,  1 de enero de 2027, 18:24:10 CET
