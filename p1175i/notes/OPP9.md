# OPP9: adversary of (Cap^{joint}_{<m}), of [F15] L1 / GUESS 8.26, and of [F16] G3

Started viernes, 1 de enero de 2027, 18:35 CET (phase 9). Re-aimed at 18:49 by the coordinator: check [F16] G3
first, then attack the selected-task form.

Sources, read:
- [F15] = IDEAS-FABLE15.md, L1;
- [F16] = IDEAS-FABLE16.md, G3, G4 and G6;
- GUESS 8.25.3, 8.25.6 and 8.26 (all of it) [G];
- ADG §13 [ADG];
- REPLY 3D.2 and 3E.5″ [RE];
- FREE §§5.1, 5.4, 5.5 [FR];
- [F] README Definition 5.0, the walk formula (l. 193–206), the C-sequence convention (l. 182) and Lemma 5.5.

No code, no web (0 of 5 fetches). Labels: PROVED (complete argument, self-checked), SKETCH, HOPE. Referee: agent
a4b8d7fb9582b0387, round 15 (§R).

## 0. Verdict

- **[F16] G3 is correct** (referee round 15: HOLDS WITH FIX, the fix applied). The recorded (Cap^{joint}_{<m}) of [RE] 3E.11E (a) / [G] 8.25.6 is **false**
  (Proposition 9.1, PROVED).
  - The recorded form quantifies over all type names and asks for a <_m-cone arm for *every* live task, where
    "live" is the ≤_m (<_{m+1}-cone) notion of 8.25.3.
  - One correction to [F16]'s proof: the bound ρ(y, v) < ω_{m+1} needs no staircase, only ρ(α, β) ≤ α
    (Lemma 9.0). With this, the counter-type defeats **every** run below the chosen p_0, as the refutation
    requires.
- **The selected form (Cap^{sel})** is what 8.26D proves.
  - Its tasks are ⊑_m-live, so G3's mechanism does not apply: a ⊑_m-live task has witnesses above every limit stage
    node (Proposition 9.4).
  - I found no Opponent labelling, reply rule or tree property that empties the selected task's <_m-cone. §2 lists
    the attempts and why each fails.
- **L1 / 8.26A–E** hold as written, modulo their cited inputs (§3), with:
  - one nit in Remark 8.26C, with a fix;
  - one robustness remark: ℵ_{m+1} arms per task come at no cost.
- §4 records the cone geometry, in which every limit stage node w_ν (ν ≥ ω_m) is a T_m-twin of the top. It shows
  why the cheapest separating invariant, ht_m, costs a label of level m + 1.

## 1. [F16] G3

**Lemma 9.0 (ρ is bounded by its lower argument) [PROVED].** For every initial segment of a C-sequence and all
α < β below its top, ρ(α, β) ≤ α.

*Proof.* Induction on β, with the walk formula ([F] l. 199):

  ρ(α, β) = max({tp(C_β ∩ α), ρ(α, min(C_β ∖ α))} ∪ {ρ(ξ, α) : ξ ∈ C_β ∩ [η_{αβ}, α)}).

- tp(C_β ∩ α) ≤ α, since C_β ∩ α ⊆ α.
- β′ := min(C_β ∖ α) lies in [α, β). If β′ = α the term is 0; otherwise it is ≤ α by induction.
- For ξ < α, ρ(ξ, α) ≤ ξ < α by induction, since α < β. ∎

**Proposition 9.1 ([F16] G3: the recorded (Cap^{joint}_{<m}) is false) [PROVED modulo the walk formula, LIT-ρ (b),
(c), [F] Definition 5.0 and Lemma 5.5 (b), and the C-sequence convention C_{γ+1} = {γ}].**

*The statement refuted* ([G] 8.25.6 with 8.25.3's definitions). There is an infinite I_c such that, for every type
name τ̇ = (k̇, j̇) and every p_0, some admissible run below p_0 (version E or L) has the following property. If
r′ ≤ r decides κ = k̇(α) and m = n(κ), then every live task (2, m, κ, β, j) with β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m has
an arm x_ν at a limit stage with w_ν <_m x_ν.
- Live means κ ∈ V^m_τ̇(β, j) at t*_m.
- V^m_t(β, j) is the set of k for which some r ≤ q and v with y <_{m+1} v ≤ γ_r satisfy the min-C thresholds on I_m,
  π_m(v) = β, and r ⊩ τ̇(v) = (k, j).
- An arm of the task satisfies r ⊩ τ̇(x_ν) = (κ, j).

*Counter-type.* Fix any I_c.
- Let k̇ ≡ 0, m := n(0) and ξ_0 := ω_m + 3.
- Put j̇(v) := ρ(ξ_0, v) if v > ξ_0 and ρ(ξ_0, v) < ω_{m+1}, and 0 otherwise. This is a P-name with values
  < ω_{m+1}, so τ̇ = (k̇, j̇) is a type name.
- Let p_0 be the condition with top ω_m + 4 such that:
  - C_{ω_m} = Lim ∩ ω_m;
  - C_γ = Lim ∩ γ for γ ∈ acc(Lim ∩ ω_m);
  - C_{δ+ω} = {δ + n : n < ω};
  - C_{γ+1} = {γ}.

  It is ⊑-coherent, and every order type is ≤ ω_m.

*Claim A.* In every run below p_0, the value r_0 := ρ(ξ_0, w_ν) is the same for all limit stages ν, and it also
equals ρ(ξ_0, α).
- C_{w_ν} = C_α ∩ w_ν at limit stages (coherence, C_α = {w_μ}), so min C_{w_ν} = w_0 := min C_α. Also w_0 > ξ_0,
  since the run lies below p_0, whose top is ω_m + 4.
- So the walk has tp(C_{w_ν} ∩ ξ_0) = 0, no tail term (η = 0 and C_{w_ν} ∩ ξ_0 = ∅), and first step w_0. Hence
  ρ(ξ_0, w_ν) = ρ(ξ_0, w_0), and likewise ρ(ξ_0, α) = ρ(ξ_0, w_0).
- By Lemma 9.0, r_0 ≤ ξ_0 = ω_m + 3.

*Claim B.* Let ν be a limit stage, and let x satisfy w_ν <_m x, with r := ρ(w_ν, x) < ω_m.
- If r_0 ≥ ω_m, then ρ(ξ_0, x) = r_0:
  - LIT-ρ (b) gives ρ(ξ_0, x) ≤ max(r_0, r) = r_0;
  - LIT-ρ (c) gives r_0 ≤ max(ρ(ξ_0, x), r), and r < r_0.
- If r_0 < ω_m, then ρ(ξ_0, x) ≤ max(r_0, r) < ω_m.

So j̇(x) ∈ {r_0} ∪ ω_m for every <_m-cone arm at a limit stage.

*Claim C.* For j ∈ {ω_m + 1, ω_m + 2}, every β < ω_{m+1} and every triple t = (q, y, g) with t ≤_m t*_m, we have
0 ∈ V^m_t(β, j). So both tasks (2, m, 0, β, j) are live, for every β.
- *Domain step, then Raise* ([FR] 5.4 (3), [F] 5.5 (b)): first extend the P-part past sup dom q^R (round 15 fix: the
  new vertex must lie outside dom q^R). Then some q′ ≤ q has top y′ with ρ(y, y′) = 0 and ht_i(y′) > g(i) for all
  i ∈ I_m.
- Extend q′ as follows:
  - C_{y′+n+1} = {y′ + n} for n < ω;
  - v := y′ + ω, with C_v = (Lim ∩ ω_m) ∪ {ω_m, ω_m + 2, ω_m + 4} ∪ {y′ + n : 1 ≤ n < ω} (omit ω_m + 2 for
    j = ω_m + 1);
  - C_{v+1} = {v};
  - an R-entry at the new vertex v + 1 with π_m(v + 1) = β.

  C_v is club in v, with accumulation points those of Lim ∩ ω_m together with ω_m. C_v coheres at them, because
  p_0 has C_γ = Lim ∩ γ there. otp(C_v) = ω_m + ω in both cases (ω_m + 3 + ω = ω_m + ω), which is ≤ ℵ_ω. So this is
  a condition r.
- *ρ(ξ_0, v + 1) = j.*
  - C_{v+1} = {v} gives ρ(ξ_0, v + 1) = ρ(ξ_0, v).
  - In the walk from v to ξ_0 = ω_m + 3:
    - tp(C_v ∩ ξ_0) = tp((Lim ∩ ω_m) ∪ {ω_m, ω_m + 2}) = ω_m + 2 (or ω_m + 1 without ω_m + 2);
    - min(C_v ∖ ξ_0) = ω_m + 4, and ρ(ω_m + 3, ω_m + 4) = 0;
    - η = ω_m, and the tail terms are ρ(ω_m, ω_m + 3) = ρ(ω_m + 2, ω_m + 3) = 0 (successor ladders).

    So ρ(ξ_0, v) = j.
- *y <_{m+1} v + 1.*
  - In the walk from v to y′: tp(C_v ∩ y′) ≤ ω_m + 3, ρ(y′, y′ + 1) = 0, and the tail terms are
    ρ(ξ, y′) ≤ ξ ≤ ω_m + 4, by Lemma 9.0. So ρ(y′, v) < ω_{m+1}.
  - LIT-ρ (b) then gives ρ(y, v + 1) ≤ max(ρ(y, y′), ρ(y′, v), ρ(v, v + 1)) < ω_{m+1}.
  - No property of the run is used here. This replaces [F16]'s appeal to the staircase.
- *Thresholds.*
  - For i ∈ I_m, y′ <_i v, so pred_i(y′) = pred_i(v) ∩ y′ and ht_i(v) > ht_i(y′).
  - pred_i(v + 1) = pred_i(v) ∪ {v}, because ρ(c, v + 1) = ρ(c, v) for c < v. So ht_i(v + 1) = ht_i(v) + 1.
  - By the convention C_{γ+1} = {γ} ([F] l. 182, also for Q's C⃗^{(i)}),
    min C^{(i)}_{h_{v+1}(i)} = ht_i(v) > ht_i(y′) > g(i).
- So r ⊩ τ̇(v + 1) = (0, j), and (r, v + 1) witnesses 0 ∈ V^m_t(β, j). ∎(Claim C)

*Conclusion.* Take any run below p_0.
- N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m ≠ ∅:
  - by Claim C at β = θ*_m, 𝒜_m(θ*_m) ≠ ∅;
  - (M2)'s choice property at θ*_m then yields such a β.

  (In version (L), the same holds with D_m.)
- By Claim A, r_0 takes at most one of the two values ω_m + 1, ω_m + 2. Let j be the other one.
- The task (2, m, 0, β, j) is live (Claim C).
- An arm of it would have j̇(x) = j ≥ ω_m with j ≠ r_0. By Claim B, no <_m-cone arm at a limit stage has this.
- κ = k̇(α) = 0, so m = n(κ). Hence the recorded statement fails in every run below p_0. ∎

*Remarks.*
- *What fails is the quantifier, not the chain.* Liveness here is a <_{m+1}-cone notion. Claim B shows that the
  <_m-cone of a limit stage freezes ρ(ξ_0, ·) at r_0 on values ≥ ω_m, so the cone cannot meet a value that is
  ≤_m-live but differs from r_0.
- [F16]'s variant (the Opponent writes ρ(ξ_0, v) into u_v on pattern slots, so the Reduction's own type name fails
  the recorded form) is SKETCH here. It needs u-values to be free on some slot of every Ω(D_β). I did not check
  this, and nothing below uses it.
- Proposition 9.1 does not touch (Res^{joint}), whose arms need not lie in the <_m-cone, or 8.25.3's
  (Clean^{joint}).

## 2. The selected form and the Opponent

**(Cap^{sel})** (as in [F16] G3's fix). For every assignment and every p_0, the run of 8.26D below p_0 satisfies the
following. Suppose r′ ≤ r decides κ = k̇(α), f* = fold_m(α) and p* = P^m_α, and put m = n(κ). Then for some
β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m there is an arm x_ν such that:
- ν is a limit stage, and w_ν <_m x_ν;
- k̇(x_ν) = κ, π_m(x_ν) = β and fold_m(x_ν) = f*;
- P_{x_ν} = p* on Ω(J_{βθ*_m}).

**Proposition 9.4 (⊑_m-live tasks meet every limit-stage cone) [PROVED modulo [RE] 3E.5″ (c), Raise, and
⊑_m-stability at t*_m].** Let k ∈ V_{t*_m}(β, J, p̄, f), with t*_m stable for this map. Let ν be a limit stage of the
run, and let p ≤ q*_m have top w_ν. Then some r ≤ p and v with w_ν <_m v ≤ γ_r have r ⊩ k̇(v) = k ∧ π_m(v) = β ∧
fold_m(v) = f ∧ Ṗ_v↾Ω(J) = p̄, and v satisfies the thresholds above any given bound.

*Proof.*
- Raise gives q ≤ p and z′ with ρ(w_ν, z′) = 0 and heights above a given f′.
- ρ(y*_m, z′) ≤ max(ρ(y*_m, w_ν), 0) ≤ m < ω_m, by 3E.5″ (c) and LIT-ρ (b). So (q, z′, max(g*_m, f′)) ⊑_m t*_m.
- By stability, k ∈ V_{(q,z′,·)}(β, J, p̄, f). A witness v has z′ <_m v, hence w_ν <_m v by LIT-ρ (b). ∎

This is 8.26D's step, isolated. It is exactly what fails for the ≤_m-live tasks of Proposition 9.1: there, a witness
above z′ is only <_{m+1}-above it, and Claim B does not transfer.

**Applying the counter-type to (Cap^{sel}) [PROVED, from 9.4 and 8.26B].** The G3 name cannot be used directly,
because 8.26 has no type names. The Opponent can, however, put G3's invariant into its label, fold or replies. Take
the label k(v) := ρ(ξ_0, v) when this is < ω_{m−1}, and 0 otherwise, or any coarsening of ρ(ξ_0, v).
- The top then has label k(α) determined by r_0 (Claim A).
- 8.26B selects β with ((κ, f*), p′) ∈ 𝒜(β), at t_β.
- 9.4 gives an arm with label κ in the <_m-cone of the scheduled limit stage.

So the invariant is matched, not escaped. If r_0 ≥ ω_m, the cone forces ρ(ξ_0, x) = r_0 (Claim B). If r_0 < ω_m,
the witness's value is supplied by stability.

**Remark 9.5 (G3-type invariants always side with the top) [PROVED from Claim B and [RE] 3C.2 (b)].** Let ν be a
limit stage, ξ < w_ν, and w_ν <_m x. If ρ(ξ, α) ≥ ω_m, then ρ(ξ, x) = ρ(ξ, w_ν) = ρ(ξ, α). If ρ(ξ, α) < ω_m, then
ρ(ξ, x) < ω_m.
- So every invariant built from {ρ(ξ, ·) : ξ < w_ν}, with values ≥ ω_m kept exactly and values < ω_m identified,
  is constant on the cone. Its constant is the top's own value.
- G3 works only because ≤_m-liveness admits task values that the top does not have. In the selected form, the task
  value is the top's, so this kind of invariant can only help the match.
- The proof is Claim B with ξ in place of ξ_0 and ρ(ξ, w_ν) = ρ(ξ, α).

**The Opponent's options against (Cap^{sel}), and why each fails.** All of these are modulo 8.26's inputs.
- (a) *Any labelling of level ≤ m − 1, as a name.* 8.26B is a proof for an arbitrary name k̇ with values < ω_{m−1}.
  The top's data lie in 𝒜(θ*_m) because the top is a witness, with r′ ≤ q*_m, y*_m <_m α, π_m(α) = θ*_m and the
  thresholds.
- (b) *A reply rule at the top, chosen after all arms.* The task set lists all ℵ_m live (k, f, β, p̄) with β ∈ N(θ*)
  ∩ θ*, each with an arm. Whatever r′ decides at α, 8.26B returns one of them.
- (c) *Labels of higher star level.* They raise m = n(κ) ≥ n_0 + 1, and the capacity count is redone at the new m.
- (d) *The tree bound |pred_m(z)| ≤ ℵ_m.* Only t_{θ*} is used, with ≤ ℵ_m system predecessors. [ADG] 12.3 shows that
  the whole system has no lower bound, and none is needed.
- (e) *π versus ht labels* (8.26C). They defeat single-triple stability, not the diagonal system. For the top and
  the arms, π_m < ht_m on both sides, because ht_m(y*_m) ≥ θ*_m.
- (f) *Split labels* ([RE] 3D.2 and its pred_i variants). Reading pred_i costs level i + 1 ([RE] 3D.2, Variants). So
  a label of level ≤ m − 1 reaches only i ≤ m − 2, and it forces only ρ(c, x) ≥ ω_i at split points. This is
  compatible with ρ(w_ν, x) < ω_m. §4 shows that separating in T_m needs ht_m, of level m + 1.
- (g) *G3-type invariants ρ(ξ, v) for fixed early ξ.* They are matched, as shown above.

What remains for the Opponent is only the inputs:
- (M1), (M2) ([EH] 2A.1);
- Lemma 8.8 (Referee 4);
- [ADG] 13.1–13.2 (P3-1);
- [RE] 3E.5″ (c) (C) and 3E.11 (F);
- [FR] F.4's inputs (SCP_δ, Raise, LIT-ρ, LIT-LHR);
- 8.26D's bookkeeping (SKETCH).

## 3. L1 / GUESS 8.26, line by line

- **Monotone; ℵ_m maps per β.** HOLDS.
  - Monotonicity is by LIT-ρ (b).
  - The count: |D_β| ≤ ℵ_m; ℵ_m^{<ℵ_m} = ℵ_m choices of J, by GCH and the regularity of ℵ_m; |Ω(J)| < ℵ_m gives
    ℵ_m choices of p̄; and ℵ_m choices of f.
- **(In1).** HOLDS as a re-reading of Lemma 8.8's proof at level m − 1. The maps go into P(ω_{m−1}), and there are
  ℵ_m of them.
  - A ⊆-decreasing sequence in P(ω_{m−1}) has < ℵ_m strict drops. So on the ω_m visits to each map, a final segment
    has no drop.
  - The chain has length ω_m, with its top ladder of type ω_m.
  - Only the regularity of ω_{i+1}, i ∈ I_m, is used in the thresholds.
- **8.26A.** HOLDS, with [ADG] 13.1 for the limits.
  - (a)–(c) as written. 13.1's hypotheses (a)–(c) hold by induction, with g kept by the attaches.
  - Heredity uses transitivity of ⊑_m (LIT-ρ (b)).
- **8.26B.** HOLDS.
  - Lemma 7.2 ([OPP7]) applies with labels (k, f) coded below ω_m, and with patterns on Ω(D_θ) ⊆ D_θ^{<ω},
    extended by 0.
  - J_{βθ*} ⊆ D_β, and |J| < ℵ_m by (M1). So the restricted map is one of those stabilised at step β, and
    heredity carries its value to t_{θ*}.
  - If 𝒜(θ*) = ∅, the choice would be vacuous. It cannot be: the top witnesses 𝒜(θ*) ≠ ∅.
- **8.26C.** HOLDS WITH A FIX.
  - V^{<m}(β) is defined only for β ∈ C_m, and β := ht_m(v) need not lie in C_m.
  - *Fix:* take β := min(C_m ∖ ht_m(v)) ≥ ht_m(v), so that still m ∈ k_v. In place of the single attach, build
    above v a <_m-chain of length β + 1 < ω_{m+1} ([ADG] 13.1 with attaches). Its top y′ has ρ(v, y′) < ω_m and
    ht_m(y′) ≥ β. Equality is possible (round 15 nit), but it is harmless: a witness v′ >_m y′ has ht_m(v′) > β.
    The same fix is already in GUESS as Referee 14's.
  - Then every witness v′ at t′ = (r″, y′, g) has ht_m(v′) > ht_m(y′) ≥ β, so m ∉ k_{v′}.
- **8.26D.** HOLDS modulo its list.
  - The limit-stage step is Proposition 9.4.
  - Verification: ρ(x_ν, α) = max(ν + 1, ρ(x_ν, w_{ν+1}), r) = ν + 1. The first-step term ρ(x_ν, w_{ν+1}) is 0 by
    the attach after the capture. The only tail term is ρ(w_ν, x_ν) = r, since w_ν is the last accumulation point of
    C_α ∩ (x_ν + 1) (round 15). So lev = m + 1 for ν ∈ [ω_m, ω_{m+1}).
  - *Robustness remark [PROVED]:* the index ι < ω_{m+1} can be restored. Run each pattern task at ℵ_{m+1} limit
    stages of B_m, enumerated in type ω_{m+1}. Each run uses only stability at t*_m, so every task gets ℵ_{m+1}
    distinct arms. This is not needed for 8.25H's one-arm use.
- **8.26E.** Its statement must read (Cap^{sel}), by Proposition 9.1 ([F16] G3). 8.26F's composition needs [F16]
  G4's direct proof (8.26D + [RE] 3E.11D + 8.24G), not 8.25H's type-name Reduction.

## 4. The cone geometry: limit-stage nodes are T_m-twins of the top

**Proposition 9.2 [PROVED modulo the walk formula, LIT-ρ (b), (c), and [RE] 3C.2 (b)].** Let ν ≥ ω_m be a limit
stage of the fusion, with top α and C_α = {w_μ : μ < ℵ_ω}. Let x > w_ν satisfy r := ρ(w_ν, x) < ω_m. Then:
- (a) pred_m(α) ⊆ w_{ω_m};
- (b) pred_m(w_ν) = pred_m(α), so ht_m(w_ν) = ht_m(α);
- (c) pred_m(x) ∩ w_ν = pred_m(α);
- (d) pred_m(α) ⊊ pred_m(x), as an initial segment, and w_ν is the node of x's T_m-chain at height ht_m(α). Hence
  ht_m(x) > ht_m(α).

*Proof.*
- (a) Let c ∈ [w_μ, w_{μ+1}) with μ ≥ ω_m. Then ρ(c, α) ≥ tp(C_α ∩ c) = μ + 1 > ω_m. For c = w_μ itself,
  ρ(w_μ, α) ≥ tp(C_α ∩ w_μ) = μ ≥ ω_m. (Equality holds at limit μ; at successors tail terms can be added. Round 15.)
  This uses the continuity of ⟨w_μ⟩. So every c ∈ pred_m(α) is below w_{ω_m}.
- (b) For c < w_ν, ρ(c, w_ν) = ρ(c, α) ([RE] 3C.2 (b), since C_{w_ν} = C_α ∩ w_ν). So
  pred_m(w_ν) = pred_m(α) ∩ w_ν, which is pred_m(α) by (a).
- (c) Let c < w_ν.
  - If ρ(c, w_ν) ≥ ω_m > r, the two triangle inequalities give ρ(c, x) = ρ(c, w_ν) ≥ ω_m.
  - If ρ(c, w_ν) < ω_m, then ρ(c, x) ≤ max(ρ(c, w_ν), r) < ω_m.

  So c ∈ pred_m(x) iff c ∈ pred_m(w_ν). Apply (b).
- (d) w_ν ∈ pred_m(x), since r < ω_m. w_ν ∉ pred_m(α), since ρ(w_ν, α) = ν ≥ ω_m. By (c), pred_m(x) ∩ w_ν =
  pred_m(α), so the least element of pred_m(x) ∖ pred_m(α) is w_ν. Its height in x's chain is
  otp(pred_m(α)) = ht_m(α). ∎

**Proposition 9.3 (the cheapest T_m-separator costs level m + 1) [PROVED from 9.2].** Let N < ω, and let the Opponent
label every v by k_v := ⟨ht_n(v) : 1 ≤ n ≤ N⟩. This is a labelling of level N + 1, since ht_N(v) < ω_{N+1}.
- For every m ≤ N, every limit stage ν ≥ ω_m and every x in the <_m-cone of w_ν, k_x ≠ k_α, because
  ht_m(x) > ht_m(α) by 9.2 (d).
- The star level of this label is n(k_α) ≥ N + 2 > N. So the label never acts at the level where Row captures.

*Proof.*
- The first bullet is 9.2 (d).
- For the second, code the label by a pairing whose code is ≥ each entry. ht_N(α) = χ(N) = sup(M′ ∩ ω_{N+1}) ≥ ω_N
  ([FR] 5.5, with ω_N ∈ M′). So k_α ∈ [ω_N, ω_{N+1}), which gives n_0(k_α) = N + 1 and n(k_α) ≥ N + 2. ∎

*Reading.*
- 9.2 says that a <_m-cone arm extends the top's entire T_m-chain. The top and w_ν are twins: the same
  predecessors, at the same height.
- So an Opponent label that is a function of v's T_m-chain up to height ht_m(α) cannot separate. To separate, it
  must see the chain's length, and ht_m is ℵ_{m+1}-valued.
- With the star level n_0 + 1, labels used at level m have level ≤ m − 1, two levels short.
- This is the structural form of "no labelling of level ≤ m − 1 keeps arms out of the <_m-cone" ([F15] L5). It is
  consistent with 8.26B–D, which prove it.
- [HOPE, not claimed] A label of level exactly m that separates <_m-cone arms from the top at level m would show that
  the n_0 + 1 rule is necessary, and not only convenient for (In1). I have no such label.

## R. Referee record

Round 15 (a4b8d7fb9582b0387): Lemma 9.0, Proposition 9.1 (G3), Proposition 9.4, Propositions 9.2 and 9.3, the
8.26C fix and the ι remark. Sent about 18:56 CET; report received viernes, 1 de enero de 2027, 19:00 CET. Nothing fails.

Verdicts:
- Lemma 9.0: HOLDS. C_β ∖ α is non-empty, so the walk formula applies, and each term is ≤ α by induction.
- Proposition 9.1: HOLDS WITH FIX.
  - p_0 and the Claim C extension are conditions. The walk computation, the bound y <_{m+1} v + 1, Claims A and B,
    and the min-C thresholds are correct.
  - *Fix, applied:* v + 1 must lie outside dom q^R, so the domain step comes before Raise. [F16]'s "the vertex is
    new" has the same gap.
  - *Nit, applied:* both order types are ω_m + ω.
  - The statement refuted is the recorded one: ∃I_c ∀τ̇ ∀p_0 ∃run, refuted for each I_c. Liveness is at t*_m with
    the <_{m+1} clause. Claim C holds at every triple, so every run is covered, 8.26D's included.
- Proposition 9.4: HOLDS modulo its list.
- Proposition 9.2: HOLDS WITH NIT, applied. ρ(w_μ, α) = μ holds only at limit μ; "≥ μ" suffices. (a) uses the
  continuity of ⟨w_μ⟩.
- Proposition 9.3: HOLDS. Under 8.25.3's convention the star is N + 1, which is still > N.
- The 8.26C fix: HOLDS. The nit ht_m(y′) ≥ β is applied. The fix is already in GUESS as Referee 14's.
- The ι remark: HOLDS modulo the bookkeeping.
- ρ(x_ν, α) = ν + 1: HOLDS WITH FIX. The first-step term ρ(x_ν, w_{ν+1}) = 0 comes from the attach; now cited.

All fixes are applied above. Not refereed, and labelled accordingly: Remark 9.5 (proved in one line from Claim B),
and the SKETCH on [F16]'s pattern-slot variant.
