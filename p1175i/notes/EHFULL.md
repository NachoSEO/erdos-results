# EHFULL.md: fullness of EH(ω_m, ω) for Erdős #1175: in 𝔻4 via (M), in the club form, and over L[K] via Komjáth + SCP_ω

Started 1 Jan 2027, 16:28 CET. Text only, no code run. One web fetch (Komjáth's scan, §9). Labels: **PROVED**
(complete argument here, self-checked; blind referee in §10), **SKETCH**, **HOPE**, **OPEN**.

Sources:
- [F] = ../../p1175f/README.md
- [Q] = p1175QAD/QAD.md
- [G] = GUESS.md
- [T] = ../../p1175h/notes/TOWER.md
- [ELC] = ../../p1175h/notes/ELC.md
- [U] = ../../p1175h/notes/U.md
- [LIT] = p1175lit/LIT.md
- [F12], [F13] = p1175ideas/IDEAS-FABLE12.md, IDEAS-FABLE13.md
- [ADG] = ADG.md

Notation:
- **EH(μ, ω)**, for regular μ: the functions μ → ω, with two of them joined iff their agreement is bounded in μ,
  equivalently of size < μ. This is Komjáth's G(μ): "joined iff they differ from some point onward" ([Ko92] p. 439,
  read at the source).
- **f_m = χ(EH(ω_m, ω))**. "Full at m" means f_m = 2^{ℵ_m} = ℵ_{m+1} under GCH.
- For [ELC]'s objects:
  - θ is regular uncountable, λ = θ⁺, D_a = a × θ;
  - z_a: D_a → E* are the rows and J_ba = {j ∈ D_b : z_b(j) = z_a(j)};
  - H_θ is the graph of Q(θ) on λ;
  - (M)_θ is as in [ELC] §1;
  - at θ = ℵ_m, write H_m.

## 0. Summary

1. **[F13] I1 and I2 are correct** (§1; PROVED, re-checked against [ELC] 3.2 and 3.4 and against the definition of
   EH).
   - (M)_θ implies χ(EH(θ, ω)) = θ⁺ under GCH.
   - In the A(θ)-extension, {b, a} ∈ H_θ ⟺ |J_ba| < θ.
   - 𝔻4 has (M)_{ℵ_m} after F_{ℵ_m} ([T] 3.3). The witness has χ > ℵ_m and survives the rest, which is
     ω_{m+1}-strategically closed (Lemma R, §4).
   - So **f_m = ℵ_{m+1} at every m ≥ 1, in every W_η, in W_η[P^η × R^η] and in the final model, with no new
     forcing.** The Komjáth insertion and its (SC1) problem are not needed.
2. **[F13] I3(a), the club form of (M), is PROVED here** (§2, Theorem 2.5, modulo [ELC] 2.5(c), 3.4, 6.4 and
   Cor 6.5/9.1 as written, and [T] 3.2's profile list).
   - In W_η, W_η[P^η × R^η] and the final model, for every club D ⊆ ω_{m+1} and every assignment on D, there is a
     match b < a in D. By I2 every match is an H_m-edge.
   - Hence **(Club-χ)(H_m)**, and **I3(b)'s set-valued choice** (ZFC from (a)).
   - There are three changes to the existing proofs:
     - the tops of [ELC] 2.5(c) are put into the club;
     - clubs added by λ-c.c. pieces contain ground clubs, which yields χ(H↾D_0) in place of χ(H);
     - the survival play of [ELC] 6.2 also decides the club.
2′. **(M^{≤2}) and (M^{<ω}) (§2A, Theorem 2A.1, PROVED modulo the same).** (M) holds for assignments
   u_a: D_a^{<ω} → θ, with agreement on J^{<ω} (so on J ∪ J²). It holds in the club, H-edge form, and in every
   model from F_{ℵ_m} on.
   - The proof is [ELC] 3.4 / 6.4 with u̇ decided on Ω(d) in each round (ω-continuity) and EK-indices on
     (λ × θ)^{<ω}.
   - Survival is the play of Theorem 2.5.
2″. **Referee caveat (§2B, Prop 2B.1, PROVED from the definitions).** The pull-back maps are all computed from
   ⟨C_γ : γ ≤ v⟩ and π(v), plus ground parameters, so a condition with γ_p ≥ v, v ∈ dom s fixes them. These maps are
   the transport b, the slice, the copy injections (pred, ht, ξ^v_ζ, e_v = ρ̄(·, v)) and ψ_v = ⟨ρ(·, v), fibre
   rank⟩ ([F] Def 5.0: these "do not change in extensions").
   - Also the split points h_v(m − 1), h_v(m). The d^j_ζ colourings are not, but they occur only in row values.
   - So p_v (on Ω(D_β × ω), map_v partial) is a fusion-independent name, and [F13]'s V^m(β, p) can be fixed in W_η,
     through the forcing relation, before the fusion. The coherent split of a top pair is read once C_α is fixed.
   - This holds as long as the row design uses no map that reads the generic above v or the fusion's nodes w_ν.
2‴. **[F13] I4's covering claim (§2C) [PROVED modulo the cited row lemmas].** Take a (U2)-arm in [RE] 3D.3's form,
   with the (M)-π-rows. Every coherent point of J_{xα} is read, through the same slot for x and α, at a tuple of
   Ω_ω(J_{βθ*}) or at ∅, with ≤ ℵ_{m−1} small-zone data (blocks < m, block m's copy range, label-forced points)
   folded into values < ω_m (Thm 2C.2). So Cor 2.6 gives the match there for every reply (Cor 2C.3).
   - Two corrections to I4 are needed: "ζ < π_m(v)" in place of 8.21A's "≤", since otherwise the endpoint ζ = β is a
     coherent uncovered point (2C.5 (a)); and block m's copy range must go into the values.
   - What is left uncovered (2C.4): the shared old layer, and block m + 1's shared copy zone Z^{m+1}, which contains
     x's self point h_x(m) when h_x(m) < χ(m). Matches force h_x(m − 1) = χ(m − 1), a liveness condition (2C.3). [RE] 3E.5 (a)'s intrinsic tag covers Z^{m+1} (checked, 2C.5 (b)).
2⁗. **The 2C.4 leftovers outside the old layer (§2D) [PROVED].**
   - Label-forced points in N_x ∪ [w_ν, x) do not occur (2D.1): the kills are inequalities of the final rows, and no
     size condition on labels is needed.
   - The self points are killed by (IK) and F4 in W_η (2D.2 (a)). They also disappear, with no (IK) and no F4, under
     a mod-4 "self tag" (2D.2 (b)).
   - The tags of [RE] 3E.5 (a), [ADG] 11.2 and 11.8, the level tags and the self tag coexist with the slots: values
     stay < ω_m and counts stay at ℵ_m (2D.3). One requirement: the first component must read the tagged row, which
     [ADG] 11.2 does not do.
   - What is left is the shared old layer only (2D.4).
2⁵. **(Res^{joint}) from Row's side (§2E) [reduction PROVED; (Res^{joint}) itself not proved].**
   - S_ν(x) ⊆ pred_{m+1}(w_ν), of size ≤ ℵ_m. A point of it stays in the residue of exactly the later arms x_μ with
     ρ̄(w_μ, x_μ) ≥ ρ̄(·, α) (2E.1). Leaving it by the choice of arms means a finer cone.
   - *New height slot* (2E.2): tag block j at positions < ω_{j−1} with [G] 8.24A's F^{j−2}, and stop chains at
     level-(m + 1) points of height < ω_{m+1}. Critical points of height < ω_{m+1} then become harmless: agreement
     there is a same-coordinate matrix agreement with pull-back b_m(ht) ∈ J. So (Res^{joint}) reduces to heights
     ≥ ω_{m+1} (Thm 2E.2C).
   - Arms at stages with |pred_{m+1}(w_ν)| ≤ ℵ_m are then clean. But a one-bit label refinement (|pred_i(v)| = ℵ_i)
     leaves at most one such arm (2E.3).
   - The top-side kill works if the witnesses take τ = 0 at the critical points of S_ν(x). This is the clause (Old-τ)
     (2E.4), a witness clause, OPEN, for p1175guess. The first version, τ = 0 at all old points, is refuted by
     [ADG] 11.3's fold.
   - Why no Row-side proof is known (2E.6):
     - capacity: ℵ_m addresses against ℵ_{m+1} heights, and [RE] 3E.5′;
     - kills need read data beyond the pattern capacity, or (Old-τ);
     - arm choice means a finer cone, which is capture-type.

     The negation is not established either.
2⁶. **Port of the (M)-side to every singular η (§2F) [PROVED, except the count at fixed points, which needs a
   row-design property (HOPE)].**
   - (M1), (M2) in all its forms, (M3) and (M4) hold at every successor cardinal θ < η (2F.1, 2F.2). They hold in W_η, in
     W_η[X_{η⁺}] for every X-slot (P^η, P^η × R^η, P^η × R^{η,τ}, fixed points included), and in W_η⁺.
     R^η_{J*} keeps its profile for uncountable J*.
   - The star levels are the successor ordinals m ≥ 2. On this side ℵ_{m−1} need not be regular.
   - The one η-dependent input is 8.24F / [RE] 3E.8E's count. [RE] 3E.8C's records list blocks.
     - So the count holds at the levels m with |δ| ≤ ℵ_{m−1} (2F.3, 2F.3′). These are cofinal at every non-fixed
       η = ℵ_δ, and they are all m ≥ 2 when δ < ω_2.
     - At fixed points no level qualifies. With a block at every j < η, position 0 of every block reads node 0 and
       jumps into Z, so the fold has η entries at every m (2F.3′ (d)).
   - If every step type is injective across blocks, records reduce to type sequences, and the count holds at every
     m ≥ 2 and every η (2F.3″). Two conditions come with this: (S0) in [F]'s block indexing (it fails in [COF]'s
     indexing, which the fixed-point rows use), and the analogue of [RE] 3E.8D (c) for the new design. [F16] N2's
     telescoped tag has this property at blocks k + 2. Limit blocks λ and blocks λ + 1 need disjoint targets, as in
     [COF] 12.9 (HOPE).
   - At non-fixed ℵ_δ with δ > ω, 3E.8C's addresses also need a rule at limit blocks.
   - *Update (§2G).* The HOPE above is settled by 2G.4, the fixed-point case by [RE] 3H.1, and the "(S0) fails"
     remark by 2G.1 (shift the zone). See item 2⁷.
2⁷. **The count at every cofinality (§2G) [PROVED modulo the cited PORT and REPLY inputs].**
   - *Letters suffice (2G.4).* Suppose (S0) holds, every chain step can be inverted from a letter of an alphabet of
     size ≤ ℵ_{m−1}, and the Z-slot names lie in a set of size ℵ_m, with ≤ ℵ_{m−1} per vertex. Then 8.24F / 3E.8E's
     counts hold, and 8.24G extends to the new Z-slots. Injective step types (2F.3″, [RE] 3H.1) are the case of a
     countable alphabet.
   - *PORT's O3 (2G.5).* At non-fixed η with δ > ω, of any cofinality, the first-coordinate Z-slots
     (Zc, ht_{m−1}(c)) and the virtual node Z-slots (Q.4's stop, per vertex, self point excluded) satisfy 2G.4. The
     residue is R^{fc} ∪ R^{nd}, the latter in Q.7's pair form. This agrees with PORT's Corollary Q.9, derived
     independently.
   - *cf η > ω with full blocks (2G.6).* There are ≤ θ < ℵ_{m−1} full blocks, so any invertible tag there is safe for
     8.24F's slot count.
     - README 7.17's agreement count for 3G.7's modified full blocks is a separate item. It is now settled by §2H
       (item 2⁸).
     - The pull-back's open items at cf > ω (R^{fc}, R^{nd}, 3G.7's Residues 1–2) are x/α-clause items.
   - *Lower bounds.*
     - Under (H), on rows with a full block at every index, the count fails at every m with |J ∖ (m+1)| ≥ ℵ_m
       (2G.3).
     - On FREE's rows, (S0) fails at every m ≤ j_0. So there the count holds at every m ≥ 2 iff δ < ω_2.
2⁸. **README Lemma 7.17 for modified full blocks at cf η > ω (§2H).** The count side is PROVED. The x/α parts are
   PROVED modulo (W1), (W1′), (IK) and 3G.4's first clause. 2H.6 (d) and two remarks in 2H.5 are SKETCH or
   conditional.
   - The agreement count survives all three ways a tag can enter the full blocks:
     - as an extra entry, including PORT's X, by stripping with a uniform code (2H.2);
     - replacing the copy by 3G.7's ladder, by [COF] 12.3 (2H.3);
     - replacing the copy by a non-injective exact-level read (κ̂ without level code), by 12.3's bounded-fibre
       variant with fibres ≤ |Z| + 1 ≤ θ (2H.4).
   - Non-injective reads never break 7.17 where 7.17 itself holds. (a) needs only (D3), and (b) needs only
     |Z| ≤ ℵ_m (2H.5).
   - 3G.7's ladder joins Clean^W with no residue (2H.3 (c)).
   - PORT's X-device at the hybrid full blocks keeps both counts. It reduces Residue 1, at every cofinality, to the
     mixed case {m, i}. That case forces lev(w_ν, x) = m, and it is empty if w_ν <_{m−1} x: PORT's O2 *form*
     (2H.6). A capture with w_ν <_{m−1} x is still needed at hybrid fixed points.
   - Recommended design (2H.7): (T1) at the cf-ω full blocks and X at the cf > ω full blocks. Injective closure; the
     only node residue is at the cf > ω blocks.
3. **Backup: the L[K] line** (§§3–7; not needed for 𝔻4).
   - **Theorem A (PROVED modulo [F] 6.2, 6.3, 9.2).** Komjáth's poset 𝕂_m over L[K] makes G^{(m)} → EH(ω_m, ω)
     while keeping χ(G^{(m)}) = ℵ_{m+1}. SCP_ω replaces ◇-in-□.
   - **Theorem B.** In L[K][∏_{m≥2} 𝕂_m], f_m = ℵ_{m+1} and (Q-AD_m) hold for all m ≥ 2.
   - **Theorem C.** The same holds with SCP_ω for a fresh C⃗ added afterwards (SKETCH for relativizing [F] 9.2).
   - OPEN: SCP_ω for the same C⃗ after 𝕂 (§5.2). Conditions are compatible through a model only at equal θ.
4. **Task 1.** f_m is undecided in L[K]. Fullness in L implies fullness in L[K] (Prop 6.1).
5. **Task 3.** Each of [F12]'s two directions splits into a part that is proved and a part that is not:
   - *Fullness.* Fullness ⟺ tag-level chromatic choice on EH (PROVED). Confined choice is impossible on EH
     (PROVED). The game-level transfer stays HOPE ([G] (Rich_m)). By I3(b), (M)^club gives the
     *unconfined* trace-aware choice for H_m, which bypasses confinement for that graph.
   - *Non-fullness.* Non-fullness ⟹ a universal π (PROVED). "⟹ Opponent wins" is not established ([ADG] §7).
   - In 𝔻4 the non-fullness branch is now empty.

## 1. [F13] I1 and I2, checked

**1.1 The EH adjacency.** [Ko92] p. 439 reads: "Two such functions are joined iff they differ from some point
onward." For regular θ, "agreement bounded" and "agreement of size < θ" are the same. [LIT] records [To11]'s
EH(θ) = (ω^θ, ⊥) with the same relation, and [Q] §0 uses A(μ, μ) in the same sense. So **"agreement of size < θ"
is the EH(θ, ω) adjacency**, as I1 uses.

**Proposition 1.2 ([F13] I1) [PROVED].** Let W ⊨ GCH, and let the rows z⃗ satisfy (M)_θ in W. Let M be the graph
on [1, λ) of the pairs b < a with |J_ba| < θ. Then:
- χ(M) > θ;
- a ↦ f_a := z_a(0, ·) ∈ ω^θ is a homomorphism M → EH(θ, ω);
- hence χ(EH(θ, ω)) = θ⁺.

*Proof.*
- Let k: [1, λ) → θ. Apply (M)_θ to k′(0) = 0, k′(a) = 1 + k(a) and u ≡ 0. A match (b, a) has k′_b = k′_a ≥ 1,
  so b ≥ 1. It is then an M-edge with k(b) = k(a). So χ(M) > θ.
- For a ≥ 1, {0} × θ ⊆ D_a, and z_a is total ([ELC] 3.4), so f_a is defined.
- On an M-edge, agree(f_b, f_a) ⊆ J_ba (read on the column 0) has size < θ. So it is bounded and f_b ⊥ f_a.
- The bound ≤ |ω^θ| = θ⁺ comes from GCH. ∎

**Proposition 1.3 ([F13] I2) [PROVED modulo [ELC] 2.5(b), 3.2, 3.4].** Let G be A(θ)-generic over
V_1 = W^A_θ. In V_1[G] and in every later model (the rows and H are fixed), for 1 ≤ b < a < λ:
{b, a} ∈ H_θ ⟺ |J_ba| < θ.

*Proof.*
- (⇒) Activation is dense ([ELC] 3.2(i), (iii)), so {b, a} ∈ F_p for some p ∈ G.
  - For j ∈ D_b ∖ d^p_b, (Sync) gives j ∉ d^p_a.
  - Some p‴ ∈ G below p has j in both domains, and (Diff) for the activated edge gives z_b(j) ≠ z_a(j).
  - So J_ba ⊆ d^p_b, a set of size < θ.
- (⇐) Let {b, a} ∉ H, let p have a, b ∈ A_p (3.2(i)), and let γ < θ.
  - The domains d^p_v, v ∈ A_p, are fewer than θ sets of size < θ. So there is ζ > γ with j = (0, ζ) in none of
    them.
  - In the filling 3.2(ii), this gives Φ = ∅ and U = {v ∈ A_p : v ≥ 1} ∋ a, b.
  - Take a proper ω-colouring of H[U] (2.5(b)) into an infinite, co-infinite part of E* ∖ {e}, and recolour a and b
    by one unused colour.
    - The recoloured map is still proper, since a and b are not adjacent.
    - (Diff) is needed only on edges of F_p ⊆ H inside U, and {b, a} ∉ F_p.
  - The result is a condition ≤ p with z_b(0, ζ) = z_a(0, ζ). By density, |J_ba| = θ. ∎

So **the match graph M equals H_θ↾[1, λ)**, and a ↦ z_a(0, ·) is a homomorphism H_θ↾[1, λ) → EH(θ, ω). Here
z is a homomorphism into partial rows on the D_a with agreement < θ.

**Corollary 1.4 (fullness in 𝔻4) [PROVED modulo [T] 3.2, 3.3, [ELC] 3.4, 6.4, Cor 6.5, 9.1, [I1], [I2]].** In 𝔻4, let
m ≥ 1 and θ = ℵ_m. Then χ(H_m) > ℵ_m and H_m → EH(ω_m, ω) hold in every model from F_{ℵ_m} on: W_η, W_η[P^η × R^η],
W_η⁺ for η > ℵ_m, and L⁻^{𝔻4}. So f_m = ℵ_{m+1} there.

*Proof.*
- (M)_θ holds after F_θ ([T] 3.3, first bullet), so Prop 1.2 applies there.
- Everything after F_θ is ω_{m+1}-strategically closed. This covers F_{θ⁺} = C(λ) ∗ A(λ) ∗ B(θ) (factors
  λ-strategically closed, < λ-closed, λ-strategically closed), the higher levels, and X_{η⁺}.
- So χ(H_m) > ℵ_m survives by Lemma R (§4), in its special case. The homomorphism and GCH persist. ∎

*Remarks.*
- Citations ([REFEREE-FABLE13] fix):
  - Prep(ν) after F_ν is [T] Cor 3.3, with [T] 3.1(iii) for ν = ρ⁺, ρ singular.
  - C(σ), A(σ) and B(ν) are σ-strategically closed ([T] Cor 3.3's proof; [ELC] §4).
  - After B(ν), (SC1) adds no subset of σ, so (M)_ν and the witness are simply absolute.
  - Lemma R gives the same, independently.
- Scope ([REFEREE-FABLE13] fix): fullness is the *necessary* condition of (AD*_m) and (Q-AD). Cor 1.4 gives
  (Q-AD)-type maps for H_m (Prop 1.3), not for the LHR graph G^{(m)}. For G^{(m)}, see §3 (L[K] line).
- It agrees with [G] 8.21B(e): the witness lies in W_η, added at F_{ℵ_m}.
- [LIT] and [G] 8.21.6 should record that "fullness at every ω_n" is now known in 𝔻4, modulo [Elc26]/[ELC].
  Whether this is already in print is unchecked; it is probably a routine extension of [Ko92].

## 2. The club form of (M) ([F13] I3(a))

**Definition.** (M)^club_θ: for every club D ⊆ λ and every assignment a ↦ (k_a < θ, u_a: D_a → θ) on D, there are
b < a in D with **{b, a} ∈ H_θ**, k_b = k_a, |J_ba| < θ and u_a↾J_ba = u_b↾J_ba. (Club-χ)(H) means χ(H↾D) > θ for every
club D.
- The H-edge clause is built in (referee fix 1). Vertex 0 is isolated in H and J_{0a} = ∅, so without it (0, a)
  would be a trivial match.
- With the clause, b ≥ 1 is automatic, and the clause survives forcing (Theorem 2.5), since H is a ground object.

**Lemma 2.1 (ELC 2.5(c) with a club) [PROVED modulo [ELC] 2.4, 2.5].** Let K be Q(θ)-generic over V ⊨ GCH. Then in
V[K], (Club-χ)(H_θ) holds.

*Proof.* Let q_0 force "Ḋ ⊆ λ is club and ḣ: Ḋ → θ properly colours H↾Ḋ". Run [ELC] 2.5(c) with three changes:
1. *Classification.* k is *bounded* if some s below the slot-k condition and some δ < λ satisfy
   s ⊩ "every top t ∈ Ḋ with ḣ(t) = k has p(t) < δ".
2. *Unbounded colours.* If k is unbounded and s ≤ r′, then s is below the slot-k condition. So s does not force
   "every top t ∈ Ḋ of colour k has p(t) < ℓ_s". Hence some s′ ≤ s and some top t with p(t) ≥ ℓ_s satisfy
   s′ ⊩ "t ∈ Ḋ ∧ ḣ(t) = k", with t < ℓ_{s′}.
3. *Ladder step i.* First extend r_i to decide some d_i ∈ Ḋ with d_i ≥ ℓ_{r_i}, and lengthen past d_i. Call the
   result s_i. Then apply change 2 below s_i if k_i is defined, or take a fresh top if it is not.
   - The top t_i has p(t_i) ≥ ℓ_{s_i} > d_i, so t_i > d_i.
   - d_{i+1} ≥ ℓ_{r_{i+1}} > t_i.
   - So y = sup_i t_i = sup_i d_i. Since Ḋ is closed, r_θ ⊩ y ∈ Ḋ.

   Records and the top y (with p(y) = γ) are built as in 2.5(c). Their legality uses only p(t_i) ≥ ℓ_{r_i}, which
   still holds.
- Some r* ≤ r_θ decides ḣ(y) = k, with y ∈ Ḋ.
  - If k is bounded, the slot-k condition is above r*, and y is a top in Ḋ of colour k with p(y) = γ > δ_k. This is
    impossible.
  - Otherwise k = k_i, and r* forces ḣ(t_i) = ḣ(y) on the edge {t_i, y} ⊆ Ḋ, which is a contradiction. ∎

**Lemma 2.2 (up to A(θ)) [PROVED modulo [T] 3.2's list of pieces].** (Club-χ)(H_θ) holds in W^A_θ, the model over
which A(θ) is forced in 𝔻4.

*Proof.* [T] 3.2 lists the pieces between Q(θ) and A(θ).
- The rest of 𝒬 is (λ+1)-strategically closed. It adds no subsets of λ, so it adds neither clubs nor colourings.
- The levels τ < θ, and X_θ ∗ C(θ), have dense size ≤ θ. Such a forcing is λ-c.c., so each new club D contains a
  ground club D_0 (the closure points of α ↦ sup of the possible values of min(Ḋ ∖ α)).
  - A θ-colouring of H↾D restricts to one of H↾D_0.
  - T1 turns that into a θ·θ-colouring in the ground, which is a contradiction. ∎

**Lemma 2.3 (λ-c.c. pieces) [PROVED].** If ℙ is λ-c.c. and p ⊩ "Ḋ ⊆ λ club", then there is a club D_0 ∈ V with
p ⊩ D_0 ⊆ Ḋ. (Standard: f(α) = sup over a maximal antichain below p of the decided min(Ḋ ∖ α), which is < λ. D_0 is
the set of limit closure points of f.)

**Lemma 2.4 ((M)^club after F_θ) [PROVED modulo [ELC] 3.4, 6.4, Cor 6.5(a), 9.1(i)].** (M)^club_θ holds in
V_1^{A(θ)}, and in V_1^{A(θ) ∗ Ḃ} for Ḃ θ-small of column type (B(ρ) or P_Λ^ρ).

*Proof.*
- *A(θ).* A(θ) is θ-centred ([ELC] 3.3(b)), so it is λ-c.c. Let (p^0, d^0) force that Ḋ is club and that
  (k̇_a, u̇_a)_{a∈Ḋ} is an assignment on Ḋ. Take D_0 ∈ V_1 by Lemma 2.3.
  - Run [ELC] 3.4 with c ranging over D_0. Step 1 is per vertex and unchanged.
  - Step 2 colours D_0 with θ colours.
  - Step 3 needs a monochromatic H-edge inside D_0, which exists by Lemma 2.2.
  - Steps 4–5 are unchanged: the common extension forces a match (b, a) with b, a ∈ D_0 ⊆ Ḋ.
- *A(θ) ∗ Ḃ.* The determined pairs are dense. Colour them by (c(α), code(p)), which gives θ classes. Like-classed
  pairs are compatible (6.4(iii); [ELC] Remark 6.6). So A(θ) ∗ Ḃ is λ-c.c. and Lemma 2.3 applies.
  - Run 6.4 on c ∈ D_0. Step 2 again uses Lemma 2.2 on D_0. Nothing else changes. ∎

**Theorem 2.5 ((M)^club survives; [F13] I3(a)) [PROVED modulo Lemmas 2.1–2.4, [I1], [I2], and for L⁻^{𝔻4} also [LIT-CF] and [G]'s arbitrary-move profile of C(λ)].** Let P be
λ-strategically closed (II survives G_λ(P)). If (M)^club_θ holds in V, it holds in V^P, for the same rows. Hence,
in 𝔻4, for every m ≥ 1, (M)^club_{ℵ_m} and (Club-χ)(H_m) hold in every model from F_{ℵ_m} on. This includes W_η,
W_η[P^η × R^η], W_η⁺ and L⁻^{𝔻4}.

*Proof.* P adds no θ-sequences. Let p_0 force that Ḋ is club and that (k̇_a, u̇_a)_{a∈Ḋ} is an assignment on Ḋ.
1. *The play.* Play G_λ(P) below p_0. At move a + 1, player I decides three things:
   - whether a ∈ Ḋ;
   - if so, (k̇_a, u̇_a), a θ-sequence, hence a ground object;
   - e_a := min(Ḋ ∖ (a + 1)).

   II plays at limits.
2. *A ground club.* Let E = {δ < λ limit : e_a < δ for all a < δ} ∈ V. E is club.
   - For δ ∈ E, II's move p_δ forces Ḋ ∩ δ unbounded in δ, hence δ ∈ Ḋ. So the decision at δ is "yes".
   - The decided assignment restricted to E lies in V.
3. *A match.* Take a match b < a in E for it in V.
   - p_{a+1} ≤ p_{b+1} forces both decisions and b, a ∈ Ḋ.
   - The rows, H and J_ba are ground objects, so {b, a} ∈ H persists.
   - So p_{a+1} forces that (b, a) is a match of the name. By density, (M)^club_θ holds in V^P.

*In 𝔻4.* After F_θ (Lemma 2.4), every later piece is λ-strategically closed: C(λ), A(λ), B(θ), the higher levels,
and P^η × R^η. So is any set iteration of them [I1]. Apply the survival part to the tail. (Club-χ)(H_m) then follows
with u ≡ 0 (the match is an H-edge by definition; Prop 1.3 is not needed). ∎

**Corollary 2.6 ([F13] I3(b)) [PROVED from Theorem 2.5; the proof is Fable's].** In the same models, let D be club,
and let 𝒜(β) (β ∈ D) be any sets of pairs (k, u) with k < θ and u: D_β → θ. Then some θ* ∈ D has the following
property. For every (k, u) ∈ 𝒜(θ*) there are β ∈ N_H(θ*) ∩ θ* ∩ D and (k, u′) ∈ 𝒜(β) with
u′↾J_{βθ*} = u↾J_{βθ*}.
- Otherwise choose an unanswered pair at each τ ∈ D. This is an assignment on D.
- A match (β, τ) in D is an H-edge (by definition of (M)^club), and it answers the pair chosen at τ. ∎

*What I did not check.* [F13] I2's "Use" identifies (AD*_m) for Z = H_m with (Club-χ)(H_m), via a transport of
D_β = β × ω_m to block-(m+1) coordinates. I have not verified that identification, or the game-level uses in [F13]
I3–I4. Those are for p1175guess and p1175reply. (The referee of [F13] notes that G′_F = Z holds only on the
transport club C_b, so (AD*_m)(H_m) needs (Club-χ), i.e. Theorem 2.5, and not only I2.)

### 2A. (M) for higher-arity patterns: (M^{≤2}) and (M^{<ω}) ([F13] I4)

For d ⊆ λ × θ put Ω(d) = d^{<ω} (named Ω to avoid a clash with [ELC]'s Φ_c and Theorem B's Φ), the finite sequences from d. This covers D_a ∪ D_a² after coding; any fixed finite
arity works the same way. Ω is monotone, |Ω(d)| < θ when |d| < θ (θ is uncountable), Ω(D_a) ⊆ T := (λ × θ)^{<ω}
with |T| = λ, and Ω is **ω-continuous**: Ω(⋃_n X_n) = ⋃_n Ω(X_n) for increasing X_n. The last holds because a
finite sequence from ⋃_n X_n lies in some X_n.

**(M^{<ω})_θ.** For every assignment a ↦ (k_a < θ, u_a: Ω(D_a) → θ) there is a match: b < a with k_b = k_a,
|J_ba| < θ and u_a↾Ω(J_ba) = u_b↾Ω(J_ba). The **club, H-edge form** (M^{<ω})^{club}_θ asks for such a pair inside any
given club D, with the assignment defined on D, and with {b, a} ∈ H_θ.

**Theorem 2A.1 [PROVED modulo [ELC] 1.1, 3.2–3.4, 6.2, 6.4, Cor 6.5, 9.1 as written, and Lemmas 2.1–2.3].**
- (a) Q(θ) ∗ A(θ) forces (M^{<ω})^{club}_θ. So does Q(θ) ∗ A(θ) ∗ Ḃ for Ḃ θ-small of column type, with the
  intermediate pieces of [T] 3.2 between Q(θ) and A(θ).
- (b) (M^{<ω})^{club}_θ survives λ-strategically closed forcing.
- (c) Hence in 𝔻4 it holds at θ = ℵ_m (m ≥ 1) in every model from F_{ℵ_m} on. This includes W_η, W_η⁺, W_η[P^η × R^η]
  and L⁻^{𝔻4}. (M^{≤2}) is the special case u_a: D_a ∪ D_a² → θ with agreement on J ∪ J².

*Proof.*
- (a), A(θ) alone. Run [ELC] 3.4, with c ranging over the ground club D_0 of Lemma 2.3. There are three changes.
  1. *Rounds.* In round n, (p^c_{n+1}, d^c_{n+1}) decides u̇_c on Ω(d^{p^c_n}_c). This is a set of size < θ, so the
     decision is one < θ-sequence, made by one extension ([ELC] 3.3(d)). At ω take the union.
     - Then d_c = ⋃_n d^{p^c_n}_c, and u̇_c↾Ω(d_c) is decided as ū_c, by ω-continuity.
  2. *Colouring.* c gets the colour (k_c, c(p^c_ω, d^c_ω), EK-index of ū_c). The EK-index is taken as a partial
     function T ⇀ θ with domain of size < θ; Lemma 1.1 applies, since |T| = λ ≤ 2^θ. This gives θ colours.
     - Two like-coloured vertices have ū_b, ū_c extended by one EK function, so they agree on Ω(d_b) ∩ Ω(d_c).
  3. *The match.* Lemma 2.2 gives a monochromatic H-edge {b, c} ⊆ D_0. Unite the two conditions and activate the
     edge, exactly as in 3.4.
     - Step 5 of 3.4 gives J_bc ⊆ d_b ∩ d_c, so Ω(J_bc) ⊆ Ω(d_b) ∩ Ω(d_c), by monotonicity.
     - So the common extension forces k_b = k_c, |J_bc| < θ and u̇_b = u̇_c on Ω(J_bc). The pair is an H-edge by
       construction.
- (a), A(θ) ∗ Ḃ. Run [ELC] 6.4 in the same way. In round n, decide u̇_c on Ω(X_n) one point at a time, in < θ moves
  (|Ω(X_n)| < θ), plus one more move. Then d_c = ⋃_n X_n exactly, and Ω(d_c) = ⋃_n Ω(X_n) is decided.
  - GCH and [ELC] 2.5(b) hold in W^A_θ (A(θ) is θ-closed and λ-c.c.), which is what 6.4 and Lemma 2.2 use there.
  - The colour adds code(p^c). λ-c.c. holds as in Lemma 2.4, and Lemma 2.2 gives the edge in D_0.
  - Steps 3–4 of 6.4 then give the match, with Ω(J) ⊆ Ω(d_b ∩ d_c).
- (b) Theorem 2.5's play. Each u̇_a is a θ-sequence (|Ω(D_a)| = θ), so I's move at a + 1 decides it, together with
  "a ∈ Ḋ" and min(Ḋ ∖ (a + 1)). The ground (M^{<ω})^{club} applied to the club E gives the pair. The H-edge and J_ba
  are ground facts.
- (c) As in Theorem 2.5. ∎

*Remark.* Nothing beyond monotonicity, ω-continuity, |Ω(d)| < θ and |T| ≤ λ is used. So the same proof gives (M^Ω)
for any such operator, for instance patterns on finite subsets of D_a, or on D_a × F for a fixed set F of size < θ (then |Ω(d × F)| < θ for |d| < θ).
An operator needing countable subsets would require rounds of length ω_1 and is not covered as stated.

### 2B. [F13]'s referee caveat: are the pull-back maps definable from v and the condition?

The caveat ([REFEREE-FABLE13], capacity item; REPLY 3C.5(a)): window patterns depend on the fusion, unless the
pull-back maps are defined from v independently of the fusion. [F13] I4 names four kinds of maps:
- the transport b;
- the slice {0} × ω_m ⊆ D_β;
- the copy injections;
- ψ_v.

**Proposition 2B.1 [PROVED from the definitions cited].** In W_η[P^η × R^η], each pull-back map of a vertex v is
computed from ⟨C_γ : γ ≤ v⟩ (the P^η-generic □_η-sequence up to v) and π(v) (the R^η-value at v), together with
ground parameters. Precisely: each map has a canonical name, and any condition (p, s) with γ_p ≥ v and v ∈ dom s fixes its value;
no extension changes it.
- *b and the slice.* These are fixed in the ground, or fixed once for the row design. They depend on v only through
  β = π_m(v), which s decides.
- *Copy injections.* The copy clause is R_j(v)(ζ) = 2·R_{j−1}(v)(e^{j−1}_v(ξ^v_ζ)) + 1 for ζ ≤ ht_{j−1}(v). It
  uses:
  - pred_{j−1}(v) = {ξ < v : ρ(ξ, v) < ω_{j−1}};
  - ht_{j−1}(v);
  - ξ^v_ζ;
  - e^{j−1}_v(ξ) = ρ̄(ξ, v) ([S] §4, Claim 4.0).

  ρ(ξ, v) depends only on ⟨C_γ : γ ≤ v⟩ (the walk recursion, [F] §2). ρ̄(ξ, v) = 2^{ρ(ξ,v)}·(2·tp{ξ′ ≤ ξ :
  ρ(ξ′, v) ≤ ρ(ξ, v)} + 1) depends only on ρ(·, v)↾(ξ + 1). [F] Def 5.0 states this outright: "ρ(u, v), the
  relations <_i below v, ht_i(v) and h_v are computed in p, and they do not change in extensions."
- *ψ_v.* ψ_v(c) = ⟨ρ(c, v), otp{c′ < c : ρ(c′, v) = ρ(c, v)}⟩ ([E] Lemma 8.2). It depends only on ρ(·, v)↾v.
- *Split points and block coding.* h_v(m − 1), h_v(m) are computed from ⟨C_γ : γ ≤ v⟩ ([F] Def 5.0: h_v is
  computed in p). The coding of blocks < m into values uses a fixed ground bijection ω_1^{ℵ_{m−1}} → ℵ_m (GCH).
- *Not covered, and not needed: the d^j_ζ colourings.* They are not determined by ⟨C_γ : γ ≤ v⟩. They occur only
  in row values, never in coordinate maps, so they do not enter map_v; they enter only through u̇_v, a name anyway.
- *Pair data.* The coherent/incoherent split of a pair (x, α) uses ρ(x, α), ρ̄(x, α), Inc and Δ′. It is decided
  once γ_p ≥ α.

**Consequence.** [F13] I4's pattern lives on Ω(D_β × ω), not on Ω(D_β) (the Remark after 2A.1 with F = ω). Let
map_v: Ω(D_β × ω) ⇀ Ω(D_v) be the partial map assembled from the maps above, and define p_v = u̇_v ∘ map_v on
dom map_v. This is a name determined by v and the reply name alone. The statement "the pattern of v is p" is forced
or refuted by conditions that decide map_v and u̇_v on ran map_v, a set of size ≤ ℵ_m. So [F13]'s sets V^m(β, p)
are defined in W_η through the forcing relation (as sets of condition–vertex pairs), *before* any fusion, from ċ, u̇
and the canonical names of the maps; they are not sets of W_η[P^η × R^η]. The "patterns are built by the fusion"
objection of REPLY 3C.5(a) concerns the window W′(ν), which is fusion-built. It does not apply to p_v.
- The coherent/incoherent split for a pair (x, α) is a function of (x, α, ⟨C_γ : γ ≤ α⟩). For the top α, C_α is
  built by the fusion, so the split is read off once C_α is fixed. This is harmless: 𝒜(θ*) quantifies over all
  conditions ([F13] 8.21F), so no statement needs the split before C_α is fixed.
- The incoherent zone (Inc, Δ′, old layers) is exactly where map_x ≠ map_α. It is untouched: [F13]'s (Clean_m) /
  REPLY (R1.2).

**Scope.** 2B.1 assumes that the row design uses only these maps (GUESS Lemma 8.1 block format with [F13] I4's E,
and the H-realisation first coordinate). A design whose maps read the P^η-generic *above* v (for example ladders of
later tops), or data chosen by the fusion (for example the w_ν), would fall outside it. I found no such map in Lemma
8.1, [S] Theorem B or [E] 8.1–8.2. The d^j_ζ colourings read more than ⟨C_γ : γ ≤ v⟩, but only in row values.
2B settles only the definability of the maps. Whether agreement on the pull-back of J_{βθ*} covers the coherent
part of J_{xα} is [F13] I4's claim, still unproved here.

### 2C. [F13] I4's covering claim for (U2)-arms, in [RE] 3D.3's exact-window form

*Added 1 Jan 2027 from 17:35 CET, at the coordinator's request. More sources: [RE] = REPLY.md (3C.1,
3C.3, 3C.8 (b), 3D.3, 3D.4 (b), 3E.4, 3E.5); [O3] = ../../p1175h/notes/OPP3.md, F2; [S] = p1175N2/SINGULAR.md §4.*

**Setting.**
- The model is W_η[P^η × R^η] (everything below is also true in later models). Fix m ≥ 2 (for m = 1 see Remark
  2C.6 (e)). Put θ = ℵ_m. H_m, z^{(m)}_β: D_β = β × ω_m → E* and J_{βγ} are as in §1. The vertices are β < ω_{m+1}.
- b: ω_{m+1} → ω_{m+1} × ω_m is [F13] I2's bijection, and C_b = {β : b[β] = β × ω_m} is a club. The c^{(m)}_ζ are
  ground proper ω-colourings of H_m↾(ζ + 1) ([ELC] 2.5 (b), Remark 6.6).
- **Rows.** These are Φ^{π,τ} of [RE] 3C.1, so:
  - the copy clause carries τ_v(j, ζ);
  - F_v(c) = ⟨Φv(ψ_v c), τ′_v(c)⟩ and z_v(c, ξ) = ⟨F_v(c), Φv(ξ)⟩;
  - J_{xα} = J¹ × A, with A = agree(Φx, Φα).

  [G] Lemma 8.1's E-data are I4's, in the following corrected form **(D)**. Write β_v = π_m(v).
  - *Block m + 1, ζ > h_v(m).* The E^m-component is 2·z^{(m)}_{β_v}(b(ζ)) for ζ < β_v, and 2·c^{(m)}_ζ(β_v) + 1 for
    ζ ≥ β_v. The "<" is strict; [G] 8.21A has "≤", and Lemma 2C.5 (a) explains the change. For β_v ∉ C_b, use 0
    where b(ζ) ∉ D_{β_v}.
  - *Block m, ζ > h_v(m − 1).* The E^{m−1}-component contains z^{(m)}_{β_v}(0, ζ), paired with whatever the design for
    level m − 1 puts there. Pairing only shrinks agreement ([RE] 3E.4 (c) (i)).
- **The pair.**
  - α is the top and x = x_ν is a (U2)-arm at a limit ν ∈ C_m ∩ B_m, with (IK) and F4 + (Sp) applied ([RE] 3C.3,
    3E.2). This is the situation of Theorem 3D.3.
  - Then lev(x, α) = m + 1, r̄ := ρ̄(x, α) ∈ [ω_m, ω_{m+1}), and h_α(i) = χ(i).
  - β := π_m(x) and θ* := π_m(α) satisfy {β, θ*} ∈ H_m and β < θ*, with both in the club D ⊆ C_b ∩ (χ(m), ω_{m+1})
    of [F13] I3 (b). Write J := J_{βθ*} ⊆ D_β.
  - L is a set of *label-forced first coordinates*: a set fixed by the assignment, such that same-label vertices
    have equal F_v↾L. Take |L| ≤ ℵ_{m−1}, for example L = {0} (pinning, [RE] 3C.8 (b)). By 2D.1 this is no
    restriction: label-forced points outside L are covered, or lie in the listed zone.

**Definitions (all are maps in the sense of 2B.1, computed from ⟨C_γ : γ ≤ v⟩ and π(v)).**
- *Small zone:* S_v := P_{<m} ∪ [0, ht_{m−1}(v)] ⊆ P_{≤m}. Since ht_{m−1}(v) < ω_m, |S_v| ≤ ℵ_{m−1}.
- *Chain of v at ξ.* Start with ξ_0 = ξ. While ξ_i ∉ S_v is a copy coordinate of v in a block P_j (ξ_i ≤ ht_{j−1}(v),
  j ≥ 2), put ξ_{i+1} = e^{j−1}_v(ξ^v_{ξ_i}) ∈ P_{j−1}. The chain stops as soon as ξ_i ∈ S_v (this test comes first,
  so upper coordinates of blocks < m count as S-stops), and otherwise at an *upper* coordinate of v. Each step is
  injective ([S] Claim 4.0 (iii)).
- *Coherent and split.* ξ ∈ A is *coherent* if the chains of x and α at ξ are one sequence with one stop type. It
  *splits at* ξ_i if the chains agree up to ξ_i, ξ_i is a copy coordinate outside S for both, and the next points
  differ.
- A first coordinate c ∈ J¹ is *coherent* if c ∈ L, or if ψ_x(c) = ψ_α(c) and this point of A is coherent. Put
  J^coh := {(c, ξ) ∈ J : c and ξ coherent}.
- *Slots* (each is unique when it exists, by injectivity). For t ∈ D_{β_v} × ω and i = (q, n) ∈ I_v := S_v × ω:
  - σ_v(j, 2n) is the coordinate whose v-chain reaches b⁻¹(j) ∈ P_{m+1} after n steps;
  - σ_v((0, ζ), 2n + 1) is the coordinate whose v-chain reaches ζ ∈ P_m after n steps (undefined for
    j ∉ {0} × ω_m);
  - κ_v(q, n) is the coordinate whose v-chain reaches q ∈ S_v after n steps.
- *Pattern.* Put I¹_v := I_v ⊔ L, with c_v(i) := ψ_v⁻¹(κ_v(i)) for i ∈ I_v and c_v(l) := l for l ∈ L. Undefined
  entries are recorded as ∗. Then p_v: Ω_ω(D_{β_v}) := (D_{β_v} × ω)^{<ω} → ω_m is:
  - p_v(∅) = code of ⟨ht_{m−1}(v), ⟨u_v(c_v(i′), κ_v(i)) : i′ ∈ I¹_v, i ∈ I_v⟩⟩;
  - p_v(⟨t⟩) = code of ⟨u_v(c_v(i′), σ_v(t)) : i′ ∈ I¹_v⟩ and ⟨u_v(ψ_v⁻¹σ_v(t), κ_v(i)) : i ∈ I_v⟩;
  - p_v(⟨t, t′⟩) = u_v(ψ_v⁻¹σ_v(t), σ_v(t′));
  - p_v = 0 on longer tuples.

  Each value is a function from ≤ ℵ_{m−1} indices, determined by ht_{m−1}(v) and L, into ω_1 + 1. There are at most
  ℵ_m^{ℵ_{m−1}} = ℵ_m of them (GCH, ω_m regular), so a ground bijection codes them into ω_m. Hence p_v is an
  admissible assignment for (M^{Ω_ω}), Theorem 2A.1 with its Remark at F = ω. It is a name fixed as in 2B.1.

**Proposition 2C.1 (the window of a (U2)-arm, block by block) [PROVED modulo [RE] 3C.1 and 3C.3 (b), [O3] F2 and [G]
Lemma 8.1].** Put h_x := h_x(m) and Z^{m+1} := [0, min(h_x, χ(m))] ⊆ P_{m+1}.
- **(a) Block m + 1.** A ∩ P_{m+1} ⊆ Z^{m+1} ∪ {ζ : max(h_x, χ(m)) < ζ < β, b(ζ) ∈ J}.
- **(b) Block m.** A ∩ P_m ⊆ [0, min(h_x(m − 1), χ(m − 1))] ∪ {ζ > max(h_x(m − 1), χ(m − 1)) : (0, ζ) ∈ J}. The first
  set lies in S_x ∩ S_α.
- **(c) Blocks j ≥ m + 2.** A ∩ P_j ⊆ ht_{j−1}[(Ē(ν) ∪ {ξ ∉ Inc_x : e_α(ξ) ∈ A ∩ P_{j−1}}) ∩ pred_{j−1}(α) ∩ w_ν],
  and e_x(ξ) = e_α(ξ) at ξ ∉ Inc_x. (Labels impose no exception here: 2D.1.)
- **(d) First coordinates.** J¹ ⊆ E(ν) ∪ {c < w_ν : ψ_x(c) = ψ_α(c) ∈ A}.

*Proof.*
- (a) Go through the ranges of block m + 1.
  - Between the two heights, parity separates.
  - Above both heights, the E^m-components must agree. For ζ ≥ θ*, c^{(m)}_ζ separates the H_m-edge {β, θ*}. For
    β ≤ ζ < θ*, x is odd and α is even. For ζ < β, b(ζ) ∈ b[β] = D_β ⊆ D_{θ*}, and equality of 2z_β(b ζ) and
    2z_{θ*}(b ζ) means b(ζ) ∈ J.
- (b) The same argument, with the slice component and with parity between the (m − 1)-heights. The copy range is
  [0, min], and it is ⊆ S_x ∩ S_α.
- (c) This is [RE] 3C.3 (b)'s block step, and F2 (d) of [O3], with (IK) killing ξ ∈ [w_ν, x], x included, and F4
  killing N̄_x. It uses Inc_x ∪ {x} = Ē(ν) ⊔ N̄_x.
- (d) This is [O3] F2 (e) with Δ′_x = E(ν) ⊔ N_x, where F4 kills N_x and (IK) kills [w_ν, x).
  - A killed c has F_x(c) ≠ F_α(c) in the final model, so no label can put it back into J¹ (2D.1). (The first version
    said that the label overrides the kill. That was wrong and is withdrawn in 2D.1.) ∎

**Theorem 2C.2 (covering) [PROVED modulo 2C.1 and 2B.1].** If p_x↾Ω_ω(J) = p_α↾Ω_ω(J), then
u_x↾J^coh = u_α↾J^coh. More precisely, every (c, ξ) ∈ J^coh is of one of four forms, with the same slot indices for
x and for α, and with t, t′ ∈ J × ω:
- (c_v(i′), σ_v(t));
- (ψ_v⁻¹σ_v(t), σ_v(t′));
- (ψ_v⁻¹σ_v(t), κ_v(i));
- (c_v(i′), κ_v(i)).

Each of these is an entry of p_v at ⟨t⟩, at ⟨t, t′⟩ or at ∅. The proof uses no property of (U2)-arms or of (IK), so
the theorem holds for every level-(m + 1) H-pair with {β, θ*} ∈ H_m and β < θ* in C_b. (U2) and (IK) enter only in 2C.4, where they
locate the rest.

*Proof.*
- *Step 0 (dichotomy).* Every ξ ∈ A is coherent or splits. Take the longest common prefix ξ_0, …, ξ_i of the two
  chains.
  - On it, each copy value is 2·⟨next value, τ, …⟩ + 1 with an injective pairing. So agreement at ξ passes down to
    ξ_i.
  - If the stop types differ at ξ_i, one side is upper and the other copies. In P_m, "∈ S_v" means "a copy
    coordinate of v", and P_{<m} ⊆ S_x ∩ S_α. So the values have different parity, and ξ ∉ A.
  - Otherwise the chains are equal (coherent), or they both continue from ξ_i to different points (a split).
- *Step 1 (coherent second coordinates).* Let ξ ∈ A be coherent, with common chain ending at ξ_k. Agreement passes
  down to ξ_k.
  - *ξ_k ∈ S_x ∩ S_α.* Then ξ = κ_x(ξ_k, k) = κ_α(ξ_k, k).
  - *ξ_k upper in a block j ≥ m + 2.* This is impossible, because d^j_{ξ_k} separates the H_{j−1}-edge {x, α} ([RE]
    3C.1, first bullet).
  - *ξ_k upper in P_{m+1}.* By 2C.1 (a), ξ_k < β and b(ξ_k) ∈ J. So ξ = σ_x(b(ξ_k), 2k) = σ_α(b(ξ_k), 2k).
  - *ξ_k upper in P_m.* By 2C.1 (b), (0, ξ_k) ∈ J. So ξ = σ_v((0, ξ_k), 2k + 1) for v = x, α.
  - Upper coordinates of blocks < m lie in S, where the chain has already stopped.
- *Step 2 (coherent first coordinates).* If c ∈ L, then c = c_v(c) for v = x, α. Otherwise q := ψ_x(c) = ψ_α(c). F_x(c)
  = F_α(c) forces Φx(q) = Φα(q), so q ∈ A, and q is coherent. By Step 1, q = σ_v(t) or q = κ_v(i) with a common
  index, and c = ψ_v⁻¹(q) for both v, since the ψ_v are injective.
- *Step 3.* Combining Steps 1 and 2 gives the four forms. The tuples lie in Ω_ω(J), so the assumption gives equal
  entries. ∎

**Corollary 2C.3 (the match on the coherent part, for every reply) [PROVED modulo 2C.2, Theorem 2A.1 with its
Remark, and [F13] I3 (b) as in Cor 2.6].**
- Cor 2.6 holds verbatim for Ω_ω-assignments. Apply it with 𝒜(β) = {(k, p) : k ∈ V^m(β, p)}, where p ranges over
  the patterns defined above. This gives θ* ∈ D with the following property. For the top's (κ, p_α) ∈ 𝒜(θ*) there
  are β ∈ N_H(θ*) ∩ θ* ∩ D and p with κ ∈ V^m(β, p) and p↾Ω_ω(J_{βθ*}) = p_α↾Ω_ω(J_{βθ*}).
- Every level-(m + 1) H-neighbour x of α with ċ(x) = κ, π_m(x) = β and p_x = p that is a (U2)-arm has
  u_x = u_α on J^coh_{xα}. This holds whatever the reply reads: π, heights, C⃗-data or walk data.
- Whether the fusion captures such an x is LIVE^ex / (R1.1). That is not touched here.
- The code at ∅ records the index set I_v, hence ht_{m−1}(v). So every match found this way has
  h_x(m − 1) = h_α(m − 1) = χ(m − 1), and therefore S_x = S_α (referee 3). This adds the condition
  "h_v(m − 1) = χ(m − 1)" on LIVE^ex's realizers. It is a level-(m − 1) datum, outside I_m ⊆ [m + 1, ω), so the
  cofinality condition on h_v↾I_m is unchanged. It is still a liveness condition, like every other component of p.
  The (β, p)-index count stays ℵ_{m+1} (8.21F).
- The condition can be dropped by taking S := P_{<m} ∪ [0, χ(m − 1)] for every v. Then the points between the two
  (m − 1)-heights are either separated by parity or stop in S, and the proof is unchanged. This is allowed only if
  χ(m − 1) is a parameter fixed before the patterns are defined. [LABEL] builds χ inside the capture construction,
  so I keep S_v.

**Proposition 2C.4 (what is not covered) [PROVED from 2C.1 and 2C.2].** Let A^split ⊆ A be the set of split points
of A. Then
  J ∖ (the four forms of 2C.2) ⊆ ((E(ν) ∪ ψ⁻¹[A^split]) × A) ∪ (J¹ × A^split).

A^split is the disjoint union of two sets.
- **A^Ē: splits in a block j ≥ m + 2.** There x <_{j−1} α, so ξ^x = ξ^α = ξ_i and e_x(ξ_i) ≠ e_α(ξ_i). By [S] (2.5),
  ξ_i ∈ Inc_x ∪ {x}. After F4 and (IK), ξ_i ∈ Ē(ν); labels cannot prevent a kill (2D.1). This is [RE]'s shared old layer.
- **A^Z: splits in Z^{m+1}.** These are the coordinates ζ ≤ min(h_x(m), χ(m)) at which x and α copy different
  block-m coordinates, together with their coherent copies in blocks ≥ m + 2.
  - There are no split points in P_m, because the copy range of P_m lies in S.

**The points that are neither covered nor in the incoherent zone:**
- **(i)** If Inc is read as [F13] I4 reads it, {ξ < x : ρ̄(ξ, x) ≤ r̄} in blocks ≥ m + 1: **one coordinate.** It is
  x's self point ζ = h_x(m) of block m + 1, when h_x(m) < χ(m) and it splits, together with its coherent copies and
  ψ-preimages. Every other split point of Z^{m+1} has ξ^x_ζ ∈ pred_m(x), where ρ̄(ξ, x) < ω_m ≤ r̄; but
  ξ^x_{h_x(m)} = x is not < x. (IK) does not reach it, since (IK) acts at j ≥ m + 2. Lemma 2C.5 (b) covers it.
- **(ii)** If Inc, Δ′ and the old layers are read as in [O3] F2 and [RE] 3C.3 (blocks ≥ m + 2 only), the exceptions lie
  in the **A^Z-part** (J¹ × A^Z) ∪ (ψ⁻¹[A^Z] × A). [RE] 3E.5 (a) calls this the shared copy zone of block m + 1 and
  treats it apart from the old layer.
  - |A^Z| ≤ ℵ_m.
  - It is shared as a set of coordinates, but x's chain pred_m(x) there may contain private vertices ≥ w_ν.
  - F4 and (IK) do not reach it, since both act at j ≥ m + 2.
  - It contains the point χ(m) of [RE] 3C.3 (e) when χ(m) < h_x(m). When they are equal, both chains go to 0 and the
    point is coherent.
  - Lemma 2C.5 (b) removes it.
- **(iii)** Under [G] 8.21A's "ζ ≤ β", that is, I4 as written: in addition, the endpoint ζ = β of block m + 1, with
  its coherent copies and ψ-preimages (Lemma 2C.5 (a)).
- **(iv)** Without (IK) (not 3D.3's form): in addition, the self points ζ = ht_{j−1}(x), j ≥ m + 2, where ξ = x.
  They lie in [O3]'s Inc_x ∪ {x}, but not in {ξ < x}.
- **(v)** [Withdrawn in 2D.1.] An earlier item listed label-forced first coordinates in N_x ∪ [w_ν, x). They do not
  occur, because the kills are inequalities of the final rows.

**Lemma 2C.5.**
- **(a) The endpoint [PROVED].** With "ζ ≤ β_v", E^m_v(β_v) would be 2·z_{β_v}(b(β_v)). But for β ∈ C_b, b(β) ∉ b[β] =
  D_β.
  - With any default d_0, E_x(β) = 2d_0 and E_α(β) = 2z_{θ*}(b(β)), where b(β) ∈ D_{θ*} ∖ D_β. So agreement at β is
    accidental, and b(β) ∉ J.
  - When h_x(m) < β, both vertices read ζ = β as an upper coordinate, so the point is coherent and not covered. (If
    h_x(m) ≥ β, then ζ = β is a copy coordinate of x and parity separates, as in [RE] 3C.3 (e).)
  - Under (D), E_x(β) is odd and E_α(β) is even, so β ∉ A.
  - No injective transport avoids this. If b(β) ∈ D_β held on a stationary set, then ζ ↦ b(ζ)_0 would be regressive
    there. By Fodor it would be constant, γ say, on a stationary set, and b would inject that set into {γ} × ω_m.
  - This is the same coordinate as min(β, θ*) in the shift attack of [RE] 3D.4 (b).
- **(b) The intrinsic tag on Z^{m+1} [PROVED; this checks [RE] 3E.5 (a)].** Pair each block-(m + 1) copy value at
  ζ ≤ h_v(m) with z^{(m)}_{β_v}(b(ζ)), using 0 if b(ζ) ∉ D_{β_v}. Let chains also stop at every coordinate of P_{m+1},
  and put σ_v(j, 2n) as before, now for all of b⁻¹[D_{β_v}].
  - Agreement only shrinks ([RE] 3E.4 (c) (i)).
  - At ζ ∈ A ∩ Z^{m+1} we have ζ ≤ χ(m) < β. So b(ζ) ∈ D_β ⊆ D_{θ*}, and the tags agree only if b(ζ) ∈ J.
  - Every coordinate whose chains agree down to P_{m+1} is then covered through the slot (b(ζ), 2n). Between the
    m-heights, parity still separates.
  - So A^Z is covered. The uncovered part shrinks to (E(ν) ∪ ψ⁻¹[A^Ē]) × A ∪ J¹ × A^Ē, which is [RE]'s shared old
    layer with its ψ- and copy-images.
  - [RE] 3E.4 (c) (level tags) and 3E.5 (b)–(c) cut it further, to Res^{m+1}_x(ν).

**Remarks 2C.6.**
- **(a) Values are needed.** R_0 ≡ 0, so P_0 ⊆ A for every pair. So "every coherent point is a pull-back point of J"
  is false as literally stated. It holds with I4's "blocks < m go into the values", extended in two ways:
  - to block m's copy range [0, ht_{m−1}(v)], which I4 omits and which has size ≤ ℵ_{m−1};
  - to the coherent copies of S in higher blocks, through the index n.
- **(b) Arity.** Only tuples of length ≤ 2 occur. So (M^{≤2}) on D × ω suffices, together with values.
- **(c) Label-forced coordinates.** The chosen L (|L| ≤ ℵ_{m−1}) is covered whether or not its points are coherent.
  - Other label-forced points are ψ-coherent, and so covered or in ψ⁻¹[A^split], or they lie in E(ν).
  - None of them lies in N_x ∪ [w_ν, x) (2D.1).
  - Label-forced second coordinates Q with |Q| ≤ ℵ_{m−1} are treated the same way. Let chains also stop at Q, add
    Q × ω to I_v, and read κ_v(q, n) as "the coordinate whose v-chain has q as its n-th point".
- **(d) Several levels.** Blocks m and m + 1 carry paired data of levels m − 1, m and m + 1. Pairing only shrinks
  agreement, and 2C.1 reads only the level-m components.
- **(e) m = 1.** Block 1 has no copy range (R_1 ≡ 0 in [S]). Put R_1(v)(ζ) := z^{(1)}_{β_v}(0, ζ) on all of P_1, and
  S_v := P_0. The proof is the same, with ω_1^{ℵ_0} = ℵ_1.
- **(f) What this gives for (R1.3).** On J^coh the match is I3 (b)'s transfer, for every reply. With 2C.5 (b),
  (R1.3) and (R1.2) meet exactly at the shared old layer: E(ν), Ē(ν) and their images. There no chromatic choice
  helps ([F13] I4, last paragraph), and [RE] 3E.7's (Clean^{m+1}_m) is the open statement.

*Not checked here:*
- the proofs of [O3] F2 and of [RE] 3C.3 (b), which are cited;
- that the fusion's stability handles the finer index (β, p). That is 8.21F's count, taken from [F13].

### 2D. The 2C.4 leftovers outside the old layer

*Added 1 Jan 2027 from 18:08 CET, at the coordinator's request. The shared old layer E(ν), Ē(ν), that is
(Clean^{m+1}_m), is not treated here. PROVED items were checked by blind referee 4 (§10). More sources: [RE] 3E.2 (c)–(e), 3E.3; [ADG] = ADG.md §11.1–11.2
and 11.8. Setting and notation are those of §2C.*

**Proposition 2D.1 (label-forced points in N_x ∪ [w_ν, x) do not occur) [PROVED from [RE] 3C.3 and 3E.2 (e)].**
Let x = x_ν be a captured arm of task (m, κ, β), in 3D.3's form, so ċ(x) = ċ(α) = κ in the final model. Then
J¹_{xα} ∩ ([w_ν, x) ∪ N_x) = ∅, whatever the labelling. In particular, the set
  L_κ := {c : F_v(c) is the same for all v > c with ċ(v) = κ}
of all label-forced first coordinates of κ is disjoint from [w_ν, x) ∪ N_x.

*Proof.*
- (IK) puts τ′_α(c) ≠ τ′_x(c) for c ∈ [w_ν, x), and F4 puts τ′_α(c) ≠ τ′_x(c) for c ∈ N_x ([RE] 3C.3 (a), 3E.2 (e)).
  So F_x(c) ≠ F_α(c) there, and c ∉ J¹.
- x and α both have label κ and differ at c, so c ∉ L_κ by definition. ∎

*Consequences.*
- A labelling that determines F(c) at a killed point cannot give the arm and the top the same label. It cannot
  force an equality that the final rows refute. So 2C.1 (d)'s remark "the label overrides the kill", 2C.4 (v) and
  the N_x-clause of 2C.6 (c) were wrong, and they are withdrawn.
- The same holds for label-forced second coordinates Q at the τ-kills of blocks ≥ m + 2. The Q-caveats in 2C.1 (c)
  and in 2C.4's A^Ē clause are withdrawn too.
- *No size condition is needed.* Take for L any label-forced set with |L| ≤ ℵ_{m−1}, for example {0} (pinning). Then
  every point of L_κ ∩ J¹ outside L is ψ-coherent, and so covered or in ψ⁻¹[A^split], or it lies in E(ν), which is
  old layer. So 2C's assumption on L restricts nothing. Row's labels do not enter, and the Opponent's need not be
  arranged.
- Whether same-label arms survive a labelling that reads the top's kill values is a liveness question, not a
  covering one. Its home is the hypothesis (LIVE^ex_f) of [RE] 3D.3 for the final, post-kill κ. 3D.3's circularity
  clause only makes ◇ guess that κ, and ċ(α) is decided after the kills ([RE] 3E.2 (e), last bullet). It is not
  touched here. The legality of (IK) and F4 never depends on labels.

**Proposition 2D.2 (self points) [(a) PROVED modulo [RE] 3E.2 (c)–(e) and 3E.3 (b); (b) PROVED].**
- **(a) (IK) and F4 kill the self points in W_η[P^η × R^η].**
  - The self point of x in block j ≥ m + 2 is ζ = ht_{j−1}(x), with ξ^α_ζ = x. It is killed by (IK)'s second clause
    (x ∈ [w_ν, x]), and also by F4, since x ∈ N̄_x ([O3] F2, "New layers"; [RE] 3E.2 (e)).
  - The coordinate (j, ζ) determines the vertex x = ξ^α_ζ (ht_{j−1} is injective on pred_{j−1}(α) ∪ {α}).
  - x lies in N̄_x and in no other arm's N̄-layer, since the N̄-layers of the arms at stages in Cap^C are disjoint
    ([RE] 3E.2 (d)).
  - x lies in the (IK) interval [w_ν, x_ν] only, since those intervals are pairwise disjoint.
  - So the coordinate carries constraints from the arm x_ν alone: one from (IK) and one from F4, both asking
    τ_α(j, ζ) ≠ τ_x(j, ζ). Hence τ_α(j, ζ) has at most one value to avoid.
  - The top's R-values are chosen after the fusion, because α lies in no earlier R-domain and every x_ν ∈ dom p_{ν+1}
    carries all its data. [RE] 3E.3 (b) checks these facts in W_η: R^η with τ-data is still < λ-closed of size λ,
    and [G] 8.15 (d) places it. So a legal value exists.
- **(b) The self tag: a row change that needs neither (IK) nor F4.**
  - In every block P_j (j ≥ 2), write the upper values as 4·⟨d^j_ζ(v), E^{j−1}_v(ζ)⟩.
  - Keep the copy clause 2·⟨…⟩ + 1 for ζ < ht_{j−1}(v).
  - At the self coordinate ζ = ht_{j−1}(v), put 4·⟨R_{j−1}(v)(0), τ_v(j, ζ), tags⟩ + 2. The self value carries
    every tag that the copy clause carries there: τ, lev, E^m (ADG 11.2, needed for its (c) at ζ = χ(m)) and q.
  - The three kinds of value now lie in different classes mod 4: upper ≡ 0, self ≡ 2, copy odd.
  - Then:
    - (i) *Agreement only shrinks.*
      - Decode by the residue mod 4, then strip: 4n ↦ 2n, and 4⟨a, t, …⟩ + 2 ↦ the old self value 2⟨p_{j−1}(a), t⟩ + 1,
        with p_{j−1} recursive as in [ADG] 11.2 (a). At the *same* coordinate, equal new values have equal
        residues and equal decoded values. So A only shrinks.
      - The decoders p_j depend on the block. So for J¹, where the values compared sit at ψ_x(c) and ψ_α(c), the
        argument works only at c ∉ Δ (the same coordinate). Cross-coordinate agreement happens only at c ∈ Δ ⊆ Δ′_x.
        Every bound treats Δ′_x wholesale (𝒲_b = (Δ′ ∪ ψ⁻¹[W]) × W, [RE] 3C.1 (a)), and F4 kills N_x there through
        the separate entry τ′. So every upper bound on A or J proved for the old rows holds ([RE] 3E.4 (c) (i)).
      - Alternatively, a block-uniform decoder ([O3] F4) makes "J¹ only shrinks" literal: use one tuple format in
        every block ≥ 2, and for m = 1 recode P_1 as 4z.
      - Φ(u) ≠ Φ(v) on H-edges transfers.
    - (ii) *No self point agrees, except a coherent one.* Let u, v be distinct, and let ζ = ht_{j−1}(u).
      - If ht_{j−1}(v) > ζ, then v's value at ζ is a copy value (odd) and u's is ≡ 2.
      - If ht_{j−1}(v) < ζ, then v's value is ≡ 0.
      - So ζ ∉ A unless ht_{j−1}(u) = ht_{j−1}(v).
      - If u <_{j−1} v, the heights differ (Claim 4.0 (ii)). So for j ≥ m + 2 no self point is in A.
      - In block m + 1 (x, α <_m-incomparable), equal m-heights make both values self values. Both read coordinate 0
        of P_m, which lies in S (0 ≤ ht_{m−1}). So the point is coherent. It is covered by κ_v(0, 1), or by
        σ_v(b(ζ), 0) when chains stop at P_{m+1} as in 2C.5 (b).
    - (iii) *Nothing else changes.* Chains, slots and coherence are defined from the maps of 2B.1, not from values.
      At the self coordinate the chain still steps to 0 ∈ P_{j−1}. Parity separations become mod-4 separations:
      upper against copy and upper against self still differ. So Theorem 2C.2 holds verbatim.
  - Effect: 2C.4 (iv), the self points of blocks ≥ m + 2 without (IK), is empty. So is 2C.4 (i), x's self point in
    Z^{m+1}, without the tag of 2C.5 (b). In [S] Theorem B's count the "one point" term disappears.

**Proposition 2D.3 (coexistence with the other tags) [PROVED].** Take the row families of §2C with (D), and add any
of the following:
- [RE] 3E.5 (a)'s intrinsic tags, z^{(m)}_{β_v}(b(ζ)) on block-(m + 1) copy values and z^{(m)}_{β_v}(0, ζ) on
  block-m copy values;
- [ADG] 11.2's E^m-tags on block-(m + 1) copy values;
- [ADG] 11.8's q-tags;
- [RE] 3E.4 (c)'s level tags (copy values and first components);
- the self tag of 2D.2 (b).

Then:
- **(a) Stripping.** Each addition is one more component inside a pairing, with a recursive stripping map ([ADG]
  11.2 (a), 11.8; [RE] 3E.4 (c) (i); 2D.2 (b) (i)). Composing the maps, agreement of the tagged rows implies
  agreement of the untagged ones at the same coordinate. So A only shrinks, and J¹ shrinks off Δ. On Δ ⊆ Δ′ the
  bounds are wholesale, as in 2D.2 (b) (i). So every window bound, count and commitment proved for the untagged rows
  holds ([ADG] 11.2 (b)).
- **(b) The slots are unchanged, and the values stay below ω_m.**
  - S_v, the chains, σ_v, κ_v and ψ_v⁻¹ are maps of 2B.1. They are computed from ⟨C_γ : γ ≤ v⟩ and π(v), and the
    tags do not enter them.
  - The pattern p_v is built from reply values u_v(·) < ω_1 on ≤ ℵ_{m−1} indices per entry, and the tags do not
    enter it either.
  - So every value of p_v is still one of ≤ ℵ_m^{ℵ_{m−1}} = ℵ_m codes. The domain Ω_ω(D_{β_v}) still has size ℵ_m.
    The (β, p)-index count stays ℵ_{m+1}, with each V^m(β, p) ⊆ ω_m.
  - The block bounds of 2C.1 only improve, and |J_{xα}| ≤ ℵ_m. With the block-(m + 1) tag of (d), also
    |A ∩ P_{m+1}| ≤ |J_{βθ*}| < ℵ_m ([F13] I2).
- **(c) Theorem 2C.2 holds for the tagged rows.** Its proof uses three facts, and each survives:
  - along a common chain, each value encodes the next value injectively (the tags are further components);
  - mixed stop types are separated (by parity, or mod 4 with the self tag; the tags sit inside the pairing);
  - the upper-part analysis of 2C.1 (a), (b). No tag touches the upper parts, except that 2D.2 (b) multiplies them
    by 4.
- **(d) The block-(m + 1) tags are one datum.** Under (D), [ADG] 11.2's tag at a copy coordinate ζ < β_v is
  E^m_v(ζ) = 2·z_{β_v}(b(ζ)). This is [RE] 3E.5 (a)'s tag up to the factor 2, so either one is enough.
  - With it, A ∩ P_{m+1} ⊆ b⁻¹[J] on all of P_{m+1}, and 2C.5 (b) applies.
  - [ADG] 11.2's remark "up to at most the point ζ = β" is empty under (D). The endpoint is then separated by
    parity (2C.5 (a)).
- **(e) One requirement: the first component must read the tagged row.**
  - [ADG] 11.2 keeps an untagged first component ⟨Φ(a)(ψ_a c), ·⟩. Then a ψ-coherent c ∈ J¹ only needs
    q = ψ(c) ∈ A_untagged. At q ∈ Z^{m+1}, the untagged agreement can split, so ψ⁻¹[A^Z] × A^t stays uncovered.
    This is the first-coordinate half of 2C.4 (ii).
  - Put F^t_v(c) := ⟨Φ^t v(ψ_v c), τ′_v(c), lev(c, v)⟩ instead. Pinning is unaffected: the Opponent folds whatever
    F_v(0) is.
  - [ADG] 11.2 (b)'s commitment claim is re-argued from the form of 𝒲_b, because "strip the first entry" does not
    compare values across blocks.
    - For c ∉ Δ′, c ∈ J¹^t needs Φ^t agreement at q = ψ_b(c), so q ∈ A^t ⊆ A ⊆ W(b, r̄).
    - Otherwise c ∈ Δ′.
    - So J^t = J¹^t × A^t ⊆ (Δ′ ∪ ψ_b⁻¹[W]) × W = W*(b, r, r̄).
  - The rest of (b) consists of upper bounds and label facts, and (d) uses only pinning and A^t. So [ADG] 11.2
    (b)–(d) hold.
  - Then q ∈ A^t, and 2C.5 (b) covers ψ⁻¹[A^Z].
- **(f) REMARK, not proved: the old-layer readings.** [ADG] 11.8's q-tags and [RE] 3E.8's κ̂-tags (which supersede
  3E.5 (b), whose first-coordinate case has a gap) plausibly fit the same slot scheme. The slot "the node of pred_i(v) at height ht_i(c)" is v-definable, and it is the
  same for x and α when c ∈ pred_i(x) ∩ pred_i(α). They concern the old layer, so they are not analysed here.

**Corollary 2D.4 (what is left) [PROVED from 2C.2, 2C.4 and 2D.1–2D.3].** Use the rows of §2C with (D), the
block-(m + 1) tag (2D.3 (d)), tagged first components (2D.3 (e)) and the self tag (2D.2 (b)). Let (x, α) be as in
§2C, with F4 applied (with or without (IK)). Then every point of J_{xα} outside the four covered forms of Theorem
2C.2 lies in
  (E(ν) ∪ ψ⁻¹[A^Ē]) × A ∪ J¹ × A^Ē,
where A^Ē is the set of coordinates of blocks ≥ m + 2 whose chains split at a point of Ē(ν). The split nodes are
shared: they lie in the old layer Ē(ν), and the first coordinates in E(ν). Their ψ- and copy-images need not be
shared. Without (IK), 2C.1 (d)'s "c < w_ν" fails, and ψ⁻¹[A^Ē] can contain arm-private c ∈ [w_ν, x). Nothing else
is left.
- *The covering needs no (IK).*
  - [w_ν, x) ∩ Δ′_x ⊆ N_x, because E(ν) ⊆ w_ν.
  - [w_ν, x) ∩ Inc_x ⊆ N̄_x, because ρ̄(ξ, α) ≥ ρ(ξ, α) ≥ ν for ξ ∈ [w_ν, α) ([O3] F2 (a), (b)).
  - F4 kills both sets. The other points of [w_ν, x) are coherent, and the self tag handles x.
  - F4 is [RE] 3E.2, and it holds in W_η by 3E.3 (b).
  - [RE] 3D.3 itself still uses (IK), to make W′(ν) independent of the arm (3C.3 (b)). That is REPLY's matter, and
    (IK) is legal in W_η (2D.2 (a)).
- Without F4, the private layers N_x and N̄_x ∖ {x} come back. They lie in Δ′ and in Inc, inside the zone.

### 2E. (Res^{joint}) from Row's side: a height slot, and the exact residue

*Added 1 Jan 2027 from 18:25 CET, at the coordinator's request. More sources: [RE] 3C.2, 3D.1–3D.2, 3E.5–3E.11
(3E.11E for (Res^{joint})); [G] 8.24A–G; [F14] = p1175ideas/IDEAS-FABLE14.md, J6–J7; [ADG] 11.3–11.5′;
[O5] = p1175opp/OPP5.md, Prop S; [O3] F2.*

**Setting.**
- The model is W_η[P^η × R^{η,τ}], with the fusion of [FR] §5.4 and the top rule (IK^κ) ([RE] 3E.11A). The rows are
  the κ̂τ-rows Φ^{κτ} of 3E.11A.
- Fix m ≥ 2, a top α, and an arm x = x_ν at a limit stage ν ∈ Ar ∩ B_m. Assume lev(x, α) = m + 1, that x is in the
  <_{m+1}-cone of w_ν, and that (x, α) ∈ T^M. Let β′ < θ′ be π_m(x) and π_m(α) in increasing order; both lie in C_m,
  and {β′, θ′} ∈ H_m. Put r := ρ̄(w_ν, x) < ω_{m+1}.
- Arms of level m + 1 lie at stages ν < ω_{m+1}, since ρ(x_ν, α) ≥ ν + 1 ([LABEL] 4.3 (d)).
- w_ν ⊴ α, by the limit rule, so below w_ν the walk data of α, of w_ν and of every w_μ with μ ≥ ν limit coincide
  ([RE] 3C.2 (b)).
- S_ν(x) = {ξ < w_ν : ω_m ≤ ρ̄(ξ, w_ν) ≤ r} ∪ {c < w_ν : ω_m ≤ ρ(c, w_ν) ≤ ρ(w_ν, x)} ([RE] 3E.8G (b)).
  - Every critical point of (x, α) below w_ν lies in S_ν(x).
  - (IK^κ) kills every critical point in [w_ν, x) (3E.11E (b)).
- A critical node is *used* if a standard step of the x-chain of a point of A reads it. A critical first coordinate
  is *used* if it lies in J¹.
- (Res^{joint}) says: every live task of (Cap^{joint}_{<m})'s list has an arm at a limit stage whose S_ν(x) contains
  no used critical point.

**Lemma 2E.1 (what S_ν(x) is) [PROVED from LIT-ρ (a), (b), [RE] 3C.2 (b), 3E.8G (b), [O3] F2, [ADG] 11.4].**
- (a) S_ν(x) ⊆ pred_{m+1}(w_ν), and |S_ν(x)| ≤ ℵ_m. Every p ∈ S_ν(x) has ht_{m+1}(p) < ht_{m+1}(w_ν).
- (b) The critical points in S_ν(x) lie in E(ν) ∪ Ē(ν) ∪ ((N_x ∪ N̄_x) ∩ w_ν), with the layers of [O3] F2.
  - If F4 with (Sp) is applied at ν ∈ C_m ([RE] 3E.2, 3E.3 (b)), the N-part is killed, and the critical points lie
    in [RE] 3E.5 (c)'s Res^{m+1}_x(ν) ⊆ E(ν) ∪ Ē(ν), which is the shared old layer of Cor 2D.4.
  - F4 is not used below.
- (c) Sharing. Let p ∈ S_ν(x) be a critical node. Let x_μ be the arm at a later limit stage μ ∈ Ar, and put
  r_μ := ρ̄(w_μ, x_μ). For first coordinates, read ρ and ψ in place of ρ̄.
  - If r_μ < ρ̄(p, α), then p is not critical for x_μ.
  - If r_μ ≥ ρ̄(p, α), then p ∈ S_μ(x_μ).

  So p stays in the residue of exactly the later arms with r_μ ≥ ρ̄(p, α). Whether it is critical for them depends on
  the two walks.
  - Leaving the residue by the choice of arms therefore means choosing r_μ small, that is, a finer cone
    (2E.6 (iii)).
  - Only [ADG] 11.4's strong coherence, ρ̄(p, x′) > ρ̄(x′, α), is bounded: at most ℵ_m arms x′ have it.

  (The first version of (c), "incoherent for all but ℵ_m later arms", was false, referee 5.)

*Proof.*
- (a)
  - For a node ξ ∈ S_ν(x), ρ(ξ, w_ν) ≤ ρ̄(ξ, w_ν) ≤ r < ω_{m+1}. For a first coordinate c ∈ S_ν(x),
    ρ(c, w_ν) ≤ ρ(w_ν, x) < ω_{m+1}. So S_ν(x) ⊆ pred_{m+1}(w_ν).
  - Counting: ρ̄(·, w_ν) is injective, and LIT-ρ (a) bounds {c : ρ(c, w_ν) ≤ ρ(w_ν, x)} by |ρ(w_ν, x)| + ℵ_0.
  - <_{m+1} is a tree order by LIT-ρ (b). So for p <_{m+1} w_ν, pred_{m+1}(p) is a proper initial segment of
    pred_{m+1}(w_ν), and therefore ht_{m+1}(p) < ht_{m+1}(w_ν).
- (b)
  - A critical point is incoherent, so it lies in Δ′_x or in Inc_x.
  - [O3] F2 splits these as Δ′_x = E(ν) ⊔ N_x and Inc_x ∪ {x} = Ē(ν) ⊔ N̄_x.
  - The second bullet is [RE] 3E.5 (c) with 3E.5″ (b).
  - F2 is proved for [G] §8.8's fusion through [LABEL] 4.3 (d). For [FR] §5.4's fusion it needs only
    ρ(u, α) ≥ ν for u ∈ [w_ν, α), which the limit rule gives. This transfer is not re-checked here.
- (c)
  - p < w_ν ≤ w_μ, and w_μ ⊴ α, so ρ̄(p, w_μ) = ρ̄(p, α).
  - If ρ̄(p, w_μ) > r_μ, then (2.4) (b) and (c) for p < w_μ < x_μ give ρ̄(p, x_μ) = ρ̄(p, w_μ), as in [RE] 3E.5″ (a).
    For first coordinates use 3E.5″ (a)'s ψ-argument.
  - Otherwise ω_m ≤ ρ̄(p, α) = ρ̄(p, w_μ) ≤ r_μ, which is the definition of S_μ(x_μ).
  - The last bullet is [ADG] 11.4, with ρ̄(p, α) ≤ r < ω_{m+1}. ∎

**Definition 2E.2 (the height slot).**
- *Rows Φ^♯.* Start from Φ^{κτ}. Every value at a position ζ of a block j ≥ 3, upper part and copy clause alike, gets
  one more component f^j_v(ζ):
  - f^j_v(ζ) = F^{j−2}_v(ζ) of [G] 8.24A if ζ < ω_{j−1};
  - f^j_v(ζ) = 0 otherwise.

  The formats are as follows:
  - upper values 2·⟨n, f⟩, where 2n is the old upper value;
  - copy values 2·⟨a, e, i, t, n, f⟩ + 1, in the notation of [RE] 3E.11A;
  - the T-tags and the κ̂-component of F read Φ^♯.

  The recursion stays well founded, because κ̂ points into earlier blocks. f reads only π(v) and the ground matrix.
  Block j serves level j − 2, so the tags depend on no level m.
- *Height stops.* Change [RE] 3E.8C's chains as follows. Let a node ξ of level m + 1 be read at a position of a block
  j ≥ m + 2, and put q = ht_{m+1}(ξ). If j = m + 2, then q is the position itself.
  - If q < ω_{m+1}, **stop**, with endpoint (m + 2, q). Its type is E, with pull-back b_m(q), if
    b_m(q) ∈ D_{π_m(v)}; otherwise it is dead.
  - If q ≥ ω_{m+1}, take the standard step, as in 3E.8C.
- *First coordinates.* Let c have level m + 1 and put q = ht_{m+1}(c).
  - If q < ω_{m+1}: addr^♯_v(c) = (m + 1, κ̂, (m + 2, q)), typed in the same way.
  - Otherwise, addr^♯_v(c) = (m + 1, ψ, addr^♯_v(ψ_v c)).
- *Injectivity.* ξ, or c, is the element of pred_{m+1}(v) at height q, and ζ = ht_{j−1}(ξ), as for 3E.8C's jumps.
- *Critical^♯ points.* A critical point is *critical^♯* if ht_{m+1} of it is ≥ ω_{m+1}.
  - **Clean^♯(x, α)** is Clean^κ with the modified chains, restricted to critical^♯ points.
  - (Clean^{♯,joint}) and (Res^{♯,joint}) are (Clean^{κ,joint}) and (Res^{joint}) with critical^♯ in place of critical.

**Lemma 2E.2A (agreement at the slot) [PROVED; the argument is [G] 8.24B (i)'s].** Let q ∈ A^♯ ∩ P_{m+2} with
q < ω_{m+1}. Then q < β′ and b_m(q) ∈ J_{β′θ′}.

*Proof.* Equal values have equal F^m-components F^m_x(q) and F^m_α(q).
- If q < β′, both components are even, because b_m[β′] = D_{β′} for β′ ∈ C_m, and equality gives b_m(q) ∈ J.
- If β′ ≤ q < θ′, one component is even (b_m(q) ∈ D_{θ′}) and the other is odd (b_m(q) ∉ D_{β′}).
- If q ≥ θ′, both are odd, and c^m_q is proper on the edge {β′, θ′} ⊆ q + 1. ∎

**Lemma 2E.2B (height stops are common at agreement) [PROVED from 2E.2A and [RE] 3E.8D (a)].**
- (a) Let ζ ∈ A^♯ lie in a block j ≥ m + 2. Suppose the common node ξ read at ζ (3E.8D (a)) has level m + 1 for both
  x and α, and q := ht_{m+1}(ξ) < ω_{m+1}. Then q ∈ A^♯ ∩ P_{m+2}.
  - Both x and α stop at (m + 2, q) with the same record.
  - The pull-back b_m(q) ∈ J_{β′θ′} is the same for both, so the stop is E-type for both and never dead.
- (b) The same holds for c ∈ J¹(J^♯) of level m + 1 with q := ht_{m+1}(c) < ω_{m+1}.

*Proof.*
- (a) If j = m + 2, then ζ = q.
  - If j ≥ m + 3, then i = m + 1 ≤ j − 2. So the copy value at ζ carries T^j_v(ζ) = Φ^♯(v)(κ̂_{m+1}(ξ)), and
    κ̂_{m+1}(ξ) = q ∈ P_{m+2}. Equal values give equal T-tags, so q ∈ A^♯.
  - 2E.2A gives q < β′ ≤ π_m of both vertices, so b_m(q) ∈ J ⊆ D_{β′}.
  - q and the record are read from the common node, and q is intrinsic.
- (b) Equal F^♯ give equal levels and equal values Φ^♯(·)(κ̂_{m+1}(c)). So q ∈ A^♯, and 2E.2A applies. c is recovered
  from (m + 1, q) in pred_{m+1}(x) ∩ pred_{m+1}(α). ∎

**Theorem 2E.2C ((Res^{joint}) may be weakened to heights ≥ ω_{m+1}) [PROVED modulo the inputs of [RE] 3E.8E and
3E.11C–D].** For Φ^♯ with addr^♯ and Clean^♯:
- 3E.8B (i) holds, with decoders p_j(2·⟨n, f⟩) = 2n and p_j(2·⟨a, e, i, t, n, f⟩ + 1) = 2·p_{j−1}(a) + 1;
- the recursive decoder q_j(2·⟨n, f⟩) = 2n, q_j(2·⟨a, e, i, t, n, f⟩ + 1) = 2·⟨q_{j−1}(a), e, i, q_{i+1}(t), n⟩ + 1,
  applied componentwise to F^♯, recovers Φ^{κτ}. So A^♯ ⊆ A^{κτ} and J^♯ ⊆ J^{κτ}. This is needed because
  3E.11C–D are stated for A^{κτ} (referee 5);
- 3E.8D (c) and Theorem 3E.8E hold;
- 3E.11C, 3E.11D and 3E.11E hold, with each pull-back now having at most three endpoints.

Hence (Clean^{♯,joint}) implies that Row wins (8.24H*), and (Res^{♯,joint}) implies (Clean^{♯,joint}). So the only
residue is the used critical points of S_ν(x) with ht_{m+1} ≥ ω_{m+1}.

*Proof.*
- *3E.8D (c).* Run the same induction.
  - At a level-(m + 1) node or first coordinate of height < ω_{m+1}, 2E.2B gives a common E-endpoint with pull-back
    in J.
  - At height ≥ ω_{m+1}, Clean^♯ makes the point non-critical, and the reads agree, as in 3E.8D (c).
  - Levels ≤ m jump, and levels ≥ m + 2 are coherent (3E.8D (b)). 3E.8D (a) and (b) do not use Clean.
- *Counts (3E.8E).* The new endpoints (m + 2, q) have pull-back b_m(q). b_m is a bijection, so each t ∈ D_{β′} gains
  one endpoint, with countably many records. So P_v(t) and P_v(s, t) keep [G] 8.24F's slot counts, and fold_m is
  unchanged. addr^♯ reads ⟨C_γ : γ ≤ v⟩ and π(v), as (M4) requires.
- *8.24G's case analysis.* Endpoints are Z-type, or E-type with pull-back in J, by 2E.2A, 2E.2B and 3E.8B (ii).
- *3E.11D.* Its induction uses only standard steps at critical nodes and critical first coordinates in
  [w_ν, x). The modified chains make fewer standard steps, and Clean^♯ asks less. The τ-components are unchanged.
- *3E.11E (b).* The critical points below w_ν lie in S_ν(x). ∎

*Bearing.*
- This is the form of [F14] J6 that fits the capacity. The absolute coordinate is b_m(ht_{m+1}(·)), which is
  injective on every <_{m+1}-chain, so each slot has one entry.
- 2E.2A makes agreement there an equality of the two matrix rows at the same coordinate, which is the form that
  (Diff) and the (M)-choice handle.
- [F14] J6's ground map g_m instead has fibres of size ℵ_m on some chains ([RE] 3E.5′). ht_{m+1} has none, but it
  leaves D when the height reaches ω_{m+1} (3E.5′, Bearing).

**Proposition 2E.3 (early arms, and why they run out) [PROVED from 2E.1 (a), 2E.2C, LIT-ρ (a), (b) and
[RE] 3C.2 (b), (d)].**
- (a) If |pred_{m+1}(w_ν)| ≤ ℵ_m, then S_ν(x) has no critical^♯ point, and Clean^♯(x, α) holds.
  - So (Res^{♯,joint}) follows from **(Early^{joint})**: every live task has an arm at a limit stage ν ∈ Ar with
    |pred_{m+1}(w_ν)| ≤ ℵ_m. Hence (Clean^{♯,joint}) follows, and Row wins with Φ^♯ (2E.2C).
- (b) Let the Opponent refine any labelling k to k^b(v) = ⟨k(v), ⟨b_i(v)⟩_{i≥1}⟩, where b_i(v) = 1 iff
  |pred_i(v)| = ℵ_i. This has ≤ 2^{ℵ_0} = ℵ_1 more values (CH), so the level is unchanged for n ≥ 2.
  - Then, in every fusion, at most one arm of the top's label at level m + 1 satisfies (a)'s hypothesis.
  - So (Early^{joint}) fails as soon as the top's label has two live tasks at some m ∈ I_c.

*Proof.*
- (a) Here ht_{m+1}(w_ν) < ω_{m+1}. So by 2E.1 (a) every point of S_ν(x) has height < ω_{m+1}. The critical points in
  [w_ν, x) are killed by (IK^κ). Then use 2E.2C.
- (b) b_{m+1}(α) = 1:
  - ρ(w_μ, α) = μ < ω_{m+1} for limit μ < ω_{m+1} ([RE] 3C.2 (d)). There are ℵ_{m+1} such μ, so
    |pred_{m+1}(α)| ≥ ℵ_{m+1};
  - |pred_{m+1}(α)| ≤ ℵ_{m+1} by LIT-ρ (a).

  So every arm x of the top's label has |pred_{m+1}(x)| = ℵ_{m+1}. This uses that the arm of a live task carries the
  top's label, as in 8.24H's match.
  - Let μ_0 be the least stage in Ar ∩ B_m whose arm has the top's label and level m + 1.
  - For every limit ν > μ_0: x_{μ_0} < w_ν, and ρ(x_{μ_0}, w_ν) = ρ(x_{μ_0}, α) < ω_{m+1}, because w_ν ⊴ α. So
    x_{μ_0} <_{m+1} w_ν, and pred_{m+1}(w_ν) ⊇ pred_{m+1}(x_{μ_0}) has size ℵ_{m+1}.
  - Arms of the top's label at level m + 1 at stages ≤ μ_0: only x_{μ_0}. ∎

*Remark.* (b) does not show that critical^♯ points of S_ν(x) are used, or even that they exist. It shows only that
the height slot cannot reach them by choosing early stages.

**Proposition 2E.4 (the top-side route) [the implication PROVED; the hypothesis OPEN].**
- (a) Consider **(Old-τ^{joint})**: for every m ∈ I_c and every live task, the fusion can take the arm x_ν, at a limit
  stage ν ∈ Ar, with:
  - τ′_{x_ν}(c) = 0 at every critical first coordinate c ∈ S_ν(x_ν);
  - τ_{x_ν}(j, ζ) = 0 at every position ζ ≤ h_{x_ν}(j − 1) whose node ξ^{x_ν}_ζ is a critical node in S_ν(x_ν).

  Criticality below w_ν uses α's walk data there, which are w_ν's, so it is known at stage ν.

  Change the top rule to **(IK^{κ,0})**: this is (IK^κ), except that the value 0 is also forbidden at every point,
  or position through its node, that is critical for some arm x_ν at a limit stage ν ∈ Ar.

  Then (Old-τ^{joint}) implies (Clean^{κ,joint}) for Φ^{κτ}, and hence Row wins (8.24H*). 2E.2 is not needed for this.
- (b) (Old-τ) is a clause on the witnesses, not on the rows.
  - The first version asked τ = 0 at all points below w_ν. That version is refuted by [ADG] 11.3's k′ (referee 5).
    k′ folds τ′_v(0) and τ_v(j, 0), and the old rule forced τ′_α(0) ≥ 1.
  - The form above spares those points, because node 0 and c = 0 have level 0 and are never critical.
  - A fold of τ at a fixed critical point would still refute it. Exempting such points needs 2E.5's label-indexed
    stops, which are a SKETCH. So the status is OPEN.
  - p_{ν+1} decides the whole entry of x_ν ([RE] 3E.11B (b)), and the Opponent's type name may read τ_{x_ν} at old
    positions.
  - The clause refers to the node w_ν. So it is a node-dependent witness clause, which [F14] J7 and [O5] Z2/Prop S
    place outside Lemma 8.8's stability method. A proof would be a density argument at capture: every witness can be
    replaced by one of the same type with τ = 0 at the critical points of S_ν(x).

*Proof of (a).*
- *Legality.* This is 3E.11B (b), with one more forbidden value.
  - Each c, and each (j, ζ) through its node, meets at most one ν ∈ Ar, so at most two values are forbidden.
  - The rule is computed from ⟨p_ν, x_ν⟩ and the walk data that r decides.
  - The verification of [FR] 5.5 does not read τ_α.
- *Cleanliness of an arm x = x_ν with (Old-τ).* A critical first coordinate c < x lies in [w_ν, x) or below w_ν.
  - In [w_ν, x), τ′_α(c) ≠ τ′_x(c) by the rule.
  - Below w_ν, c is a critical point of S_ν(x), so τ′_x(c) = 0 ≠ τ′_α(c).
  - Either way F^{κτ} differs, so c ∉ J¹.
- *Chains.* Run 3E.11D's chain argument. At the first standard step that reads a critical node ξ_k, the position ζ_k
  lies below both heights, and ξ^x_{ζ_k} = ξ^α_{ζ_k} = ξ_k.
  - If ξ_k ∈ [w_ν, x), then τ_α ≠ τ_x there by the rule.
  - If ξ_k < w_ν, then ξ_k is a critical node in S_ν(x), so τ_x = 0 ≠ τ_α there.
  - So ζ_k ∉ A^{κτ}. ∎

**Remark 2E.5 (label-indexed stops) [SKETCH].** Fix, for each label value κ, a set L_κ of at most ℵ_{m−1} positions
in blocks ≥ m + 2. Add "the position lies in L_{k(v)}" to the stop rule, as a Z-type endpoint.
- fold_m keeps ≤ ω_m · ℵ_m^{ℵ_{m−1}} = ℵ_m values.
- Z(x) = Z(α) for same-label pairs, so 8.24G's (Z, ·) cases read the reply from the fold.
- This absorbs agreement that a fold forces at fixed positions of blocks ≥ m + 2 ([ADG] 11.5, in the form
  "fold Φ^♯(v)↾Y"). It does not absorb agreement at positions that move with the pair ([ADG] 11.5′).
- The addresses then read k(v). That is allowed, since fold_m and P_v are names of v and the assignment (k, u).
- Not checked against 3E.11D's chain claim.

**2E.6 Exactly why (Res^{joint}) is not proved [the facts PROVED or cited; the conclusion a remark].** After 2E.2C,
the residue is a used critical point p ∈ S_ν(x) with ht_{m+1}(p) ≥ ω_{m+1}. At a node, "used" is a cross-read
R^♯_{j−1}(x)(y_x) = R^♯_{j−1}(α)(y_α) with y_x ≠ y_α ([RE] 3E.8F), together with equal τ-components. There are
three ways to make such a point harmless, and each one stops at a stated obstruction.
- **(i) A common slot.**
  - The slot must lie in D_{β′} and hold ≤ ℵ_{m−1} entries with a common index, since pattern values are < ω_m
    ([G] 8.24F).
  - So there are ℵ_m addresses in all. The top always has ℵ_{m+1} level-(m + 1) nodes (2E.3 (b)'s proof, with
    |pred_m(α)| ≤ ℵ_m), at distinct heights. So no fixed map of heights into addresses is injective on them, and the
    rows do not control which of them are used.
  - Every map into ω_{m+1}, height-based or not, is constant on some <_{m+1}-chain of type ω_m ([RE] 3E.5′).
    ht_{m+1} escapes this only by leaving D.
  - Compressing heights by the vertex's own height, through an injective coherent ρ̄ on ω_{m+2}, makes the slot
    common except at heights q with ρ̄(q, h_α(m+1)) ≤ ρ̄(h_x(m+1), h_α(m+1)). This is the same residue, one walk up,
    on the heights. [SKETCH: whether [RE] 3D.2 (b)'s H-adjacency of the heights makes that set small is not
    checked.]
- **(ii) A kill, where the two values differ.**
  - A read has ℵ_{m+1} possible values, which is more than pattern values < ℵ_m can hold ([RE] 3E.8I (b)). The
    ω-valued rows cannot carry it either.
  - Shifted (Diff): the family Σ that A(θ) fixes before P^η has ≤ θ injections, so it cannot contain all ℵ_{m+1}
    possible transitions ([RE] 3E.6 (c)). It is not excluded that fewer suffice.
  - Top-side anti-tags need (Old-τ) (2E.4), which is a witness clause.
- **(iii) A choice of arms.**
  - Early stages are refuted by k^b (2E.3 (b)).
  - By 2E.1 (c), a point p leaves the residue of a later arm x_μ iff ρ̄(w_μ, x_μ) < ρ̄(p, α). Choosing such arms for
    all used points is capture in a finer cone of w_μ. It meets the capacity bound of [RE] 3E.8G's remark, as
    (Cap_{<m}) does: |{w : ρ̄(w, z) < δ}| ≤ |δ| + ℵ_0 ≤ ℵ_m for δ < ω_{m+1}.
- *Moving points.* With the height slot, [ADG] 11.5′'s moving points at block-(m + 2) positions < ω_{m+1} are already
  harmless. Only positions ≥ ω_{m+1} remain.

**Conclusion.**
- No Row-side proof of (Res^{joint}) is known. With ω-valued rows and (M)-patterns of capacity ℵ_{m−1}, each route
  stops at the obstruction stated above. This is not a proof that none exists.
  - Its sharpest Row-side form is (Res^{♯,joint}) (2E.2C).
  - What is still missing is a choice statement: of stages ((Early^{joint}), refuted for two tasks by k^b), of the
    arms' τ-entries ((Old-τ^{joint}) in 2E.4's restricted form, OPEN), or of cones ((Cap_{<m})-type).
- Its negation is not established either.
  - No labelling is known that forces a used critical^♯ point for all arms of a task.
  - Fixed-position folds are absorbed (2E.5, SKETCH).
  - [ADG] 11.5′'s moving points depend on the pair, and nothing here bounds which arms they hit.
- (Old-τ^{joint}) belongs to p1175guess, which owns witnesses and capture.

### 2F. Port: the (M)-side of Theorem 8.26.1D at a general singular η

*Added 1 Jan 2027 from 19:03 CET, at the coordinator's request. This is the "Port" section requested as "EHFULL §3".
It is placed as §2F so that §§3–10 keep their numbers. More sources: [F16] = IDEAS-FABLE16.md (G1, G2,
N2); [COF] = ../../p1175h/notes/COF.md (Cor 1.3, 12.7–12.9, 13.6–13.8, 14.1); [T] §§2, 3, 10, 14; [G] 8.16, 8.24D–F, 8.26.1D–F;
[RE] 3E.8C–E. When this was written, p1175port/ was empty and [RE] had no §3G, so the fixed-point X-slot is read from
[T] 2.2.*

**Setting 2F.0.**
- The forcing is 𝔻4 over L⁻, or its variant with R at fixed points ([T] 2.2, the design rule of 15:40; [F16] G1 (c)'s
  𝔻4^R). η = ℵ_δ is singular. There are four cases:
  - (Nω) not a fixed point, cf η = ω;
  - (N>) not a fixed point, cf η > ω;
  - (Fω) and (F>) fixed points (δ = η), of either cofinality.
- The X-slot X_{η⁺} is one of P^η × R^η, P^η × R^{η,τ} ([G] 8.26.1F (B)), or P^η alone (fixed points, [T] 2.2). Here
  R^η = R^η_{J*} for a set J* ⊆ δ of star levels, of any size.
- L⁻ has GCH and no inaccessibles, so it has no weakly inaccessibles either, and 𝔻4 keeps its cardinals and
  cofinalities ([T] 2.4). So every regular uncountable θ < η is a successor cardinal ℵ_{i+1}, i < δ. A level m < δ can carry (M)-rows iff ℵ_m is regular, that is, iff m is a successor
  ordinal.
- On the (M)-side, 8.26.1D uses:
  - (M1) = Prop 1.3;
  - (M2) = Thm 2A.1 with Thm 2.5 and Cor 2.6;
  - (M3): the ground proper ω-colourings c^{(m)}_ζ of H_m↾(ζ + 1) ([ELC] 2.5 (b)), used in 8.24B with Lemma 8.1. At
    every successor θ they are (H2) of [T] 3.2, and they persist, being ground objects (referee 6);
  - (M4) = Prop 2B.1;
  - implicitly, [G] 8.24F's counts ([RE] 3E.8E), which make the patterns θ-valued, so that (M2) applies to them.

  §§2C–2D are not inputs (8.26.1D's "not used" list); see 2F.5.

**Proposition 2F.1 ((M) at every regular θ < η, in every model) [PROVED modulo the inputs of Prop 1.3, Thm 2.5,
Cor 2.6 and Thm 2A.1, read at θ, and [T] 2.1, 2.2 (profiles), 2.4, 3.1 (iii), 3.2].** Let θ be a successor cardinal
and λ = θ⁺. In 𝔻4 and in its variant:
- (a) Prop 1.3 holds from A(θ) on. So does Cor 1.4 at θ: χ(H_θ) > θ and H_θ → EH(θ, ω), so EH(θ, ω) is full.
- (b) The following hold in every model from F_θ on:
  - (M)^club_θ and (Club-χ)(H_θ);
  - Cor 2.6;
  - (M^Ω)^club_θ for every Ω as in 2A.1's Remark, in particular Ω_F(d) = (d × F)^{<ω} for a ground set F with
    |F| < θ.
- (c) In particular, (b) holds in W_η, in W_η[X_{η⁺}] for every X-slot of 2F.0, and in W_η⁺, for every singular
  η > θ: of cofinality ω or not, fixed point or not.
- (d) For every J* ⊆ δ, R^η_{J*} has size η⁺ and is < η⁺-closed. This includes uncountable J* and fixed points. So
  [T] 2.2's profile, and with it [T] Lemma 9.3, holds for the port's R-factors, and for R^{η,τ} too.

*Proof.* The proofs of 1.3, 2.1–2.6 and 2A.1 use only the following facts about θ:
- θ is regular and uncountable, and λ = θ⁺;
- GCH holds;
- [ELC]'s A(θ) is built on H_θ, with (H1)–(H2) ([T] 3.1);
- the list of pieces around F_θ.

Nothing uses θ = ℵ_m with m < ω. I check the list at a general successor θ.
- *Up to A(θ) (Lemma 2.2, [T] 3.2).* [T] 3.2 is stated for every successor σ.
  - The rest of 𝒬 is (λ+1)-strategically closed.
  - The levels below θ have dense size ≤ θ. This is [T] 2.4's bound, from 2.1 (b). It includes ℙ_x for every fixed
    point x with x⁺ ≤ θ, and, when x⁺ < θ, also the level F_{x⁺} with its X-slot P^x (× R^x) and its P_Λ^x.
  - [T] Lemma 10.6 (ℙ_x has antichains of size x⁺) does not interfere, also when θ = x⁺ (referee 6). ℙ_x has dense size
    ≤ x^x = x⁺ ≤ θ ([T] 10.1 (b)), and Lemma 2.2 needs only dense size ≤ θ, hence the λ-c.c. No chain condition at x is
    used.
  - X_θ ∗ C(θ) has dense size ≤ θ. X_θ is trivial unless θ = x⁺ with x singular. Then X_θ is P^x × R^x, P^x, or
    P^x × R^{x,τ}, of size x⁺ = θ by (d).
- *A(θ) and Build (Lemma 2.4, Thm 2A.1 (a)).*
  - For θ = ρ⁺, Build(ρ) is B(ρ) if ρ is regular, and P_Λ^ρ if ρ is singular, fixed point or not.
  - It comes directly after A(θ), and it is θ-small of column type ([T] 3.1 (iii); [ELC] Cor 6.5 (a), 9.1 (i)).
  - For θ = ℵ_1, Build is trivial.
- *After F_θ (Thm 2.5, 2A.1 (b), (c)).* The later pieces are:
  - F_λ = C(λ) ∗ A(λ) ∗ B(θ) (X_λ is trivial, since θ is regular);
  - the levels F_σ with σ = ν⁺ > λ, which are (ν+1)-strategically closed with ν ≥ λ;
  - every X_{x⁺} with x > θ singular, fixed point or not; this includes X_{η⁺}. P^x is (x+1)-strategically closed at
    every cofinality ([T] 2.2; [G] 8.10 (i)), R^x is < x⁺-closed by (d), and x ≥ λ.

  So every piece is λ-strategically closed, and so are the set initial segments of the tail [I1]. Theorem 2.5's play
  then applies verbatim. For L⁻^{𝔻4}, add [LIT-CF], as in 2.5.
- (a) and (c) follow as in Cor 1.4 and in Thm 2.5's "in 𝔻4" step.
- (d)
  - A condition is an s with |dom s| ≤ η and s(v) ∈ ∏_{m∈J*} ω_{m+1}.
  - The product has size ≤ η^{|J*|} ≤ η^η = η⁺ (GCH). So |R^η| ≤ (η⁺)^η = η⁺.
  - A decreasing sequence of fewer than η⁺ conditions has as union a function whose domain has size ≤ η. So the
    union is a lower bound. ∎

*Which rows.*
- Every successor level m < δ carries (M)_{ℵ_m}-rows z^{(m)}_β (β < ω_{m+1}), together with H_m, b_m and the club
  C_m. All of these are ground objects of W_η.
- This includes the levels x + 1 just above fixed points x < η.
- Limit levels carry none: ℵ_m is singular there, and 𝔻4 has no A(ℵ_m).
- On the (M)-side no condition on m − 1 is needed.
  - 8.24B (ii) reads only σ^m = z^{(m)}_β(0, ·).
  - At a level m − 1 that is not a star level, the F^{m−1}-part of the tag E^{m−1} can be 0. Setting a component to
    0 coarsens the rows, so the reason is not stripping: 8.24B (ii) and [RE] 3E.8B (ii) read only σ^m, and F^{m−1}
    serves only targets of level m. [G] already does this with F^1 := 0 (referee 6).
  - The counts of 2F.3 do not use the regularity of ℵ_{m−1}. [F16] G1 (a) asks for m − 1 ∈ J*; whether other parts
    of 8.24A–G need it is p1175port's check.

**Proposition 2F.2 (pull-back maps at every η; port of Prop 2B.1) [PROVED from the definitions, with LIT-ρ in its
cofinality-free form, [COF] Cor 1.3 for [E] 8.2, and [COF] 12.8 for [F] 4.1 (iii) at ordinal levels].** Work in
W_η[P^η × R^η_{J*}], in any of the four cases and for any J*.
- *What the maps depend on.* Each pull-back map of a vertex v at a level m ∈ J* is computed from:
  - ⟨C_γ : γ ≤ v⟩;
  - the single R-value s(v) = ⟨π_m(v) : m ∈ J*⟩;
  - ground parameters.

  A condition (p, s) with γ_p ≥ v and v ∈ dom s fixes the maps of all levels at once.
- *2B.1's list at ordinal levels i < δ.*
  - ρ(·, v) and ρ̄(·, v): walks along the □_η-sequence. ρ̄(·, v) is injective (LIT-ρ).
  - pred_i(v) and ht_i(v) = h_v(i) < ω_{i+1} (LIT-ρ (a)).
  - lev(ξ, v): the least i with ρ(ξ, v) < ω_i, an ordinal < δ.
  - κ̂_i(ξ) = ht_i(ξ).
  - ψ_v, which is cofinality-free.
  - ξ^v_ζ and the copy injections.
  - The transports b_m and the clubs C_m, which belong to level m only.
  - For window and hybrid designs: X_b(v), h′_v(b) and π_b, which are read from ρ, ρ̄ and the ground design 𝔇
    ([T] 14.0, 14.2).
- The block codings use ground bijections between sets of size ℵ_m (GCH).
- The d-colourings again occur only in row values.
- *Consequences.*
  - The pattern names Ṗ^m_v are canonical for every m ∈ J*, and (M4) holds level by level.
  - With uncountably many levels, ⟨Ṗ^m_v : m ∈ J*⟩ is still one name for each v.
  - No step of 8.26.1D uses two levels' patterns at once: step (2) fixes m = n(κ).
- *Fixed points.* With X_{η⁺} = P^η alone there is no π(v), so there are no (M)-π-rows at all. So the port needs R^η
  in the slot ([T] 2.2's 15:40 rule). By 2F.1, the (M)-side does not care which R-factor is chosen. ∎

**2F.3 Slots and counts when there are many levels ([F16] G2, on the (M)-side).**

G2 concerns row *values*: rows are ω-valued, so a level tag i ∈ δ cannot be coded injectively once δ ≥ ω_1. The
(M)-rows carry no level tags, and slots are *indices* of patterns, not values. So G2 does not reach the (M)-side.
What does reach it is the *number* of slots, which is η-dependent through the records of addresses.

Fix a successor ordinal m ≥ 2 and θ = ℵ_m. An address is (endpoint, record) ([G] 8.24D, [RE] 3E.8C). Let F_m be the
set of records that occur, for any vertex.

**Lemma 2F.3 (when 8.24F's counts hold) [PROVED: cardinal arithmetic under GCH].** Assume:
- (S0) |Z(v)| ≤ ℵ_{m−1} for every v. This holds in [F]'s block indexing (|P_j| = ℵ_j), since
  Z(v) ⊆ P_{<m} ∪ (P_m ∩ [0, ht_{m−1}(v)]) and ht_{m−1}(v) < ω_m. In [COF]'s indexing P_{<m} already has size ℵ_m, as
  8.24D notes.
- (S1) F_m is a ground set of size ≤ ℵ_m.
- (S2) For every v and every endpoint q, at most ℵ_{m−1} addresses of v have endpoint q. This counts the addresses
  of positions and of first coordinates alike.

Then:
- fold_m(v) has ≤ ℵ_m values;
- each slot P_v(t) and each slot P_v(s, t) has ≤ ℵ_{m−1} entries, with ω_1 values, and is coded injectively into
  ω_m;
- so P_v: D_β ∪ D_β² → ω_m is an (M^{≤2})-assignment at θ = ℵ_m, and 2F.1 (b) applies to it;
- if moreover |F_m| ≤ ℵ_{m−1}, the slot-indexed form on Ω_{F_m}(D_β) (§2C's Ω_ω, with F_m in place of ω) is also
  covered by 2A.1's Remark.

Conversely, suppose that some v and some slot have ≥ ℵ_m entries. The Opponent's u_v is arbitrary, so the possible
contents of that slot number ≥ 2^{ℵ_m} > ℵ_m. Then there is no injective code into ω_m, and (M2) at θ = ℵ_m cannot be
applied to 8.24F's patterns as they are defined.

*Proof.* Under GCH, 2^κ = κ⁺ for every infinite κ, and κ^μ = κ for regular κ > μ.
- *Z-type addresses.* v has ≤ ℵ_{m−1} of them, by (S0) and (S2). They come from the ground set
  (P_{<m} ∪ P_m) × F_m, of size ≤ ℵ_m by (S1).
  - So fold_m(v) = ⟨h_v(m−1), a partial function on pairs of them with values < ω_1⟩ has
    ≤ ω_m · (ℵ_m)^{ℵ_{m−1}} = ℵ_m values.
  - This uses that ℵ_m is regular (m is a successor) and > ℵ_{m−1}.
- *P_v(t).* By [RE] 3E.8E, t has ≤ 2 endpoints. By (S2) each has ≤ ℵ_{m−1} addresses. So P_v(t) has ≤ ℵ_{m−1}
  entries, taken from a ground set of size ≤ ℵ_m. So it has ≤ ℵ_m^{ℵ_{m−1}} = ℵ_m possible contents. P_v(s, t) is
  the same.
- *What is used.* The arithmetic needs only that ℵ_m = ℵ_{m−1}⁺ is regular. m ≥ 2 is a requirement of the design
  (h_v(m−1), 8.24D), not of the arithmetic. The regularity of ℵ_{m−1} is not used.
- *The converse.* Fix v and vary u_v on the slot's entries. Distinct u give distinct contents. ∎

**Lemma 2F.3′ (records at ℵ_δ, with [RE] 3E.8C's addresses) [PROVED from the definitions in 3E.8C].** Port addr*
to blocks j < δ. At successor blocks it is verbatim. At a limit block j there is no P_{j−1} and no h_v(j−1), so a
rule is needed there; (a) holds for any rule that steps to a lower block, because chains then stay finite
(referee 6).
- (a) A record is a finite sequence of blocks, step types and levels: ordinals < δ, or letters of a finite alphabet.
  So |F_m| ≤ |δ| + ℵ_0, and (S2) holds with the bound |δ| + ℵ_0.
- (b) Hence 2F.3 holds at every successor m ≥ 2 with |δ| ≤ ℵ_{m−1}.
- (c) *Not a fixed point.* Then |δ| < η, so |δ| = ℵ_γ for some γ < δ (γ = 0 when δ is countable). The levels in (b)
  are the successors m ≥ max(2, γ + 1), a set cofinal in δ.
  - Every m ≥ 2 qualifies for countable δ (ℵ_{ω·2}, ℵ_{ω²}, ℵ_{ω^ω}, …) and for |δ| = ℵ_1 (ℵ_{ω_1}, ℵ_{ω_1+ω},
    ℵ_{ω_1·2}, …). For δ = ω_ω, the levels are m ≥ ω + 1.
  - (Nω): take star levels m_n ↑ δ in this set. The θ_n = ℵ_{m_n} carry (M)_{θ_n} in every form, by 2F.1. This is
    the "(M)_{η_n}" of the coordinator's question.
  - (N>): J* may be any set of successors in [max(2, γ + 1), δ). Uncountable J* is covered by 2F.1 (d) and 2F.2.
- (d) *Fixed points.* Here |δ| = η > ℵ_m for every m < η, so (b) gives nothing.
  - In 3E.8C, the jump-block entry of a record ranges over the blocks j ≥ m + 2 that read the node.
  - Suppose that, for some vertex, a node of level ≤ m is read below the heights in ℵ_m or more blocks. Its jumps
    all end at the one endpoint κ̂_i(ξ). Unless that endpoint is dead, some slot (the fold, a P_v(t) or a
    P_v(s, t)) then has ≥ ℵ_m entries, and the converse of 2F.3 applies to it.
  - This happens unconditionally when 3E.8C's rows have a block at every j < η (referee 6). Position 0 of every block
    reads node 0, which has level 0 (ρ(0, ·) = 0), and its jump ends at κ̂_0(0) ∈ P_1 ⊆ Z(v) ([RE] 3E.8F). So at a
    fixed point the fold has η entries, for every v and every m, and the converse of 2F.3 applies.
  - So the fixed-point rows must bound these blocks, or else remove the block entry (2F.3″).

**Lemma 2F.3″ (injective steps remove the block record) [inversion and counts PROVED (the inversion of [RE] 3E.8C);
the x/α clause is conditional].** *[Update: generalised by 2G.4, where letters from an alphabet of size ≤ ℵ_{m−1} suffice; under
(H), on rows with a full block at every index, the hypothesis fails once |J| ≥ ℵ_1 (2G.3); it is realised at cf-ω fixed points by [RE] 3H.1.]* Assume that for
every vertex v and every step type, the successor map of that type is injective on its whole domain, across all
blocks. The step types are the standard step, the jump or tag step, and the ψ- and κ̂-branches for first
coordinates. Then:
- addr*_v(ζ) may be replaced by (endpoint, sequence of step types);
- a first-coordinate address may be replaced by (branch type, reduced address of the image). The level entry is then
  redundant: ψ_v is injective, and the κ̂-level i is read off the block P_{i+1} of the endpoint.

The reduced address still determines the point, for each v. So F_m is countable, and (S1) and (S2) hold with ℵ_0.
Given (S0), the counts of 2F.3 then hold at every successor m ≥ 2, at every singular η, fixed points included.
- *The x/α clause is conditional (referee 6).* The reduced address is a function of the full one. So it is the same
  for x and α wherever the full addresses are equal. [RE] 3E.8D (c) proves that equality only for 3E.8C's rows, whose
  jump violates the hypothesis. For an injective design, such as N2's, the analogue of 3E.8D (c) must be proved for
  that design. It is not proved here.
- *(S0) is a real requirement at fixed points.* [COF]'s windowed and hybrid rows have |P_b| = ℵ_{b+1} and
  |P_pre| = ℵ_{s_0+1}. In that indexing (S0) fails at every m, so the fixed-point design must use [F]'s indexing for
  the zone Z.

*Proof.* Induct on the length of the type sequence. Given the endpoint and the last type, the injectivity of that
type recovers the previous point; repeat. ∎

*Which designs satisfy the hypothesis.*
- *Standard steps.* 8.24D's κ^j_v is injective and maps into P_{j−1}, so the standard step is injective across
  blocks at ℵ_ω. The same holds in any design in which the copy targets of distinct blocks are disjoint: (D1) of
  [COF] 13.6 and 14.1, and [COF] 12.9.
- *3E.8C's jump is not injective as a position map.* The node map ξ ↦ κ̂_i(ξ) is injective ([G] 8.25G (d)), but the
  position map ζ ↦ κ̂_i(ξ^v_ζ) is not: a node of level i ≤ m that is read in blocks j ≠ j′ jumps to the same
  coordinate ht_i(ξ) from both (referee 6's wording). That is why 3E.8C's record lists blocks. At ℵ_ω there are countably many blocks, and
  at a non-fixed ℵ_δ there are |δ| (2F.3′ (c)).
- *[F16] N2's telescoped tag is injective where it is defined.* It steps from block j to ht_{j−2}(ξ) ∈ P_{j−1}, so
  it is defined only at blocks j = k + 2. Blocks λ + 1 with λ a limit have no j − 2; they go with the limit blocks
  below (referee 6).
  - Within block j it is injective. ht_{j−2} is injective on pred_{j−2}(v), because
    pred_{j−2}(ξ) = pred_{j−2}(v) ∩ ξ there (subadditivity, LIT-ρ).
  - Distinct blocks have distinct target blocks.

  [PROVED for the step maps; N2 itself is a SKETCH in [F16].]
- *Limit blocks and fixed points.* Where δ > ω, and at fixed points, the telescoped step from a limit block λ and
  from λ + 1 needs a target rule with disjoint ranges, as in [COF] 12.9. [HOPE; this is for p1175port and p1175reply.]

**2F.4 Summary by case [the parts as labelled above].**

| case | θ with (M)_θ (2F.1) | X-slot survival | maps (2F.2) | counts (2F.3) |
|---|---|---|---|---|
| (Nω) | all successor ℵ_{i+1} < η | yes | yes | with 3E.8C's addresses (and, for δ > ω, a limit-block rule): all successors m ≥ max(2, γ+1), where |δ| = ℵ_γ; cofinal m_n |
| (N>) | same | yes (R^η with uncountable J*: 2F.1 (d)) | yes | same; J* may be uncountable |
| (Fω), (F>) | same, including x⁺ for fixed points x < η | yes: P^η, P^η × R^η, R^{η,τ}; also P^x × R^x for x < η | yes, but only with R^η in the slot | never with 3E.8C's block records (2F.3′ (d)); at every m ≥ 2 under 2F.3″'s injectivity, given (S0) in [F]'s indexing and the analogue of 3E.8D (c) (HOPE for the rows) |

**2F.5 §§2C–2D at a general η [SKETCH, except as stated].** These are not inputs of 8.26.1D.
- In 2C.2 and 2D.3 (b), the slot indices t ∈ J × ω become J × F_m. So Ω_ω becomes Ω_{F_m}, and the value count
  ℵ_m^{ℵ_{m−1}} = ℵ_m stays. This holds whenever 2F.3's hypotheses hold with |F_m| ≤ ℵ_{m−1}: 2F.3′ (b), or 2F.3″.
  [PROVED, as a count.]
- 2D.3 (a) is a stripping argument with no η in it, and it survives any coding of the tags. [PROVED at every η.]
  2D.3 (c) holds relative to Theorem 2C.2 at η, which rests on 2C.1, a SKETCH at ℵ_δ (below). [PROVED relative to
  2C.2 at η.] 2D.3 (d)–(e) use [ADG] 11.2's tags and [G] 8.9 (a)'s commitment sets, which are ℵ_ω objects.
  [SKETCH]
- 2C.1, 2C.4 and 2D.1–2D.2 rest on [RE] 3C.1, 3C.3 and 3E.2–3E.3, and on [O3] F2, which are written at ℵ_ω. Their
  arguments are level-local (lev and ρ̄ at ordinal levels), but I have not re-read them at ℵ_δ. [SKETCH]

**Note for p1175port and p1175reply (what transfers).**
- *Transfers unchanged, at every singular η (PROVED, 2F.1–2F.2).* (M1), (M2) (club, set-valued, (M^{<ω}) and
  (M^Ω) with |F| < θ), (M3) and (M4) hold at every successor cardinal θ < η. They hold in W_η, in W_η[X_{η⁺}] for
  P^η × R^η, P^η × R^{η,τ} or P^η, and in W_η⁺. They survive the fixed-point slots P^x × R^x, for x above or below θ.
  R^η_{J*} keeps [T] 2.2's profile for uncountable J*. The pull-back maps at a level depend only on that level and
  on s(v), so the indexing by uncountably many levels is harmless.
- *The star levels.* These are the successor ordinals m ≥ 2. ℵ_{m−1} need not be regular for the (M)-side.
- *The one η-dependent input is 8.24F / 3E.8E's count.* 3E.8C's records list blocks, so they cost |δ|.
  - The counts hold at every level m with |δ| ≤ ℵ_{m−1}. That is cofinal at every non-fixed point, and it is all
    m ≥ 2 when δ < ω_2. For δ > ω, 3E.8C's addresses need a rule at limit blocks (any rule that lowers the block).
  - At fixed points, with a block at every j < η, they fail for every m: node 0 is read at position 0 of every block
    and jumps into Z, so the fold has η entries.
  - The fix is to make every step type injective across blocks: N2's telescoped tag (defined at blocks k + 2), plus
    disjoint targets at limit blocks λ and at λ + 1, as in [COF] 12.9. Then records are type sequences and the counts
    hold at every m ≥ 2, at every η (2F.3″). Two conditions come with this:
    - (S0) in [F]'s block indexing. It fails in [COF]'s indexing, which the fixed-point rows use.
    - The analogue of [RE] 3E.8D (c), equal addresses for x and α, proved for the new design.

    The design is p1175port's and p1175reply's.
- *Update (§2G).*
  - (S0) holds in [COF]'s blocks with the shifted zone (2G.1).
  - The count needs letters, not injectivity (2G.4).
  - PORT's O3 is 2G.5.
  - At cf > ω the count is never the obstruction (2G.6).

### 2G. The count at every cofinality: letters, multiplicity and Z-slots

*Added 1 Jan 2027, 19:40–20:20 CET, at the coordinator's request. The original task was to turn 2F.3″ (HOPE) into
PROVED or a clear failure, at every m ≥ 2 and every singular η.*

*At 19:55 the coordinator re-aimed the task, citing REPLY §3H. Lemma 3H.1 shows that REPLY 3G's fixed-point design at
cofinality ω is an instance of 2F.3″: it has no jump step, its step types are injective across blocks ((D1)), and
(S0) holds for 3G.3′'s shifted zone. So that case is not redone here. This section treats what is left:*
- *PORT's O3: 8.24F–G with first-coordinate and virtual node Z-slots, at non-fixed η with δ > ω;*
- *singulars of uncountable cofinality with full blocks.*

*Sources: [PORT] = PORT.md (P.1, P.3–P.4, P.8, P.10–P.13, (W1′); as of 19:49); [RE] 3E.8A–E, 3G.2–3G.7,
3H.1; [FREE] Lemma F.1; [G] 8.24A, 8.24D–G.*

**Answer in brief.**
- *Letters, not injectivity (2G.4).* The counts of 8.24F / 3E.8E hold at m whenever three things hold:
  - (S0);
  - every chain step can be inverted, given v, from a letter of a fixed alphabet of size ≤ ℵ_{m−1};
  - the Z-slots are names from a set of size ℵ_m, at most ℵ_{m−1} of them per vertex, each decodable from v.

  2F.3″ (injective step types) is the case of a countable alphabet, and 3H.1 is an instance of it. 8.24G extends
  verbatim to the new Z-slot types.
- *Non-fixed η, every δ > ω, every cofinality (2G.5).* PORT's letters are (block, kind), and |δ| ≤ ℵ_{j_0} ≤ ℵ_{m−1}.
  PORT's first-coordinate Z-slots (Zc, ht_{m−1}(c)), and the virtual node Z-slots at D_bad with Q.4's per-vertex
  stop rule, satisfy 2G.4. So **O3 is PROVED**, modulo PORT P.7′, P.8, Q.6 and Q.7. The residue is R^{fc} ∪ R^{nd}
  (Q.7's pair residue). PORT §Q (Corollary Q.9) closes O3 in the same form; the two derivations were made
  independently and agree.
- *cf η > ω with full blocks, fixed or not (2G.6).* There are ≤ θ = cf η ≤ ℵ_{s_0} < ℵ_{m−1} full blocks. So any tag
  at full blocks that is invertible from (block, tag value) is safe for 8.24F's slot count, including tags at full
  blocks of cofinality > ω.
  - This settles the slot count for 3G.7's design. README 7.17's *agreement* count for the modified full blocks
    ([COF] 12.3's closure) is a different count. It is settled in §2H.
  - 3G.7's Residues 1–2 and PORT's R^{fc}, R^{nd} are failures of the x/α clause (G2), not of the slot count.
- *Where the count does fail (2G.3).* It fails on rows with a full block at every index whose tags re-read node 0
  ((H)), at every m with |J ∖ (m+1)| ≥ ℵ_m. This is 2F.3′ (d)'s situation, in general form. On FREE's rows, (S0)
  already fails at every m ≤ j_0. So with FREE's rows the count holds at every m ≥ 2 iff j_0 = 1, that is,
  iff δ < ω_2.
- *Indexing (2G.1).* Use [COF]'s blocks with the zone shifted down one block, as in 3H.1 (c) and PORT P.1 (b).

**Setting 2G.0.**
- Blocks are in [COF]'s indexing. P_b (b ∈ J) has size ℵ_{b+1} and its copy range reads nodes of pred_b(v) (full
  block) or of a window X_b(v) ⊆ pred_b(v). [F]'s P_{b+1} is [COF]'s P_b.
- lev(ξ, v) is the least l ≥ 1 with ρ(ξ, v) < ω_l ([COF] §5). It is never a limit, and lev(ξ, v) ≤ b for
  ξ ∈ pred_b(v).
- The base set is P_0 at non-fixed η (size ℵ_{j_0}, [FREE] F.1) and P_pre in window and hybrid designs (size
  ℵ_{s_0+1}).
- A star level m is a successor with m − 1 ∈ J, and:
  - m − 1 ≥ j_0 at non-fixed η, which is what (S0) needs (PORT's I_c asks m − 1 ≥ j_0 + 1);
  - m − 1 ≥ s_0 + 1 in window and hybrid designs ([RE] 3G.2).
- The pair is (x, α) ∈ T^M with lev(x, α) = m + 1.
- Chains run from blocks ≥ m + 1 and stop in P_base ∪ P_{≤m}, or above a height.
- |δ| = ℵ_γ (γ = 0 if δ is countable).

**2G.1 Indexing and (S0) [PROVED; agrees with [RE] 3H.1 (c) and PORT P.1 (b)].**
- The zone is Z(v) = P_base ∪ P_{<m−1} ∪ (P_{m−1} ∩ [0, h_v(m−1)]), where h_v(m−1) = ht_{m−1}(v), or the window
  height h′_v(m−1). This is 8.24D's Z(v) = P_{<m} ∪ (P_m ∩ [0, h_v(m−1)]) in [F]'s labels.
- |Z(v)| ≤ |P_base| + |m|·ℵ_{m−1} + ℵ_{m−1} = ℵ_{m−1}. Here P_{<m−1} consists of blocks of size ≤ ℵ_{m−1}, and the
  height is < ω_m.
- The E-types are those of 3E.8E:
  - q ∈ P_{m−1} above the height is E-type, with pull-back (0, q);
  - q ∈ P_m is E-type, with pull-back b_m(q), if b_m(q) ∈ D_{π_m(v)}, and dead otherwise.
- Referee 6's "(S0) fails in [COF]'s indexing" is about reading [F]'s labels literally in [COF]'s blocks. With the
  shift, (S0) holds. No further re-indexing is needed at fixed points.

**2G.2 The count is a multiplicity condition [PROVED: 2F.3 and its converse, restated].** For an endpoint q of v,
let μ_m(v, q) be the number of positions of v whose chain ends at q. Put μ_m := sup μ_m(v, q) over v and over the
Z-type and live E-type q. Assume (S0), that the Z-type addresses lie in a fixed set of size ≤ ℵ_m, and that the
E-type addresses are indexed relative to their pull-back, as in PORT Q.5.
- If μ_m ≤ ℵ_{m−1}, the counts of 8.24F / 3E.8E hold at m (2F.3).
- If μ_m ≥ ℵ_m, and some first coordinate c_0 has a live address, the count fails at m. The entries (c_0, p), for p
  ending at q, all lie in one slot, and u_v is arbitrary on them (2F.3, converse). The slot is fixed by the types of
  c_0's address and of q:
  - the fold, if both are Z-type;
  - P_v(s) or P_v(t), if exactly one is E-type (s or t being its pull-back);
  - P_v(s, t), if both are E-type.

**Lemma 2G.3 (where the count fails: full-reading rows and re-reading tags) [PROVED].**
- (a) Suppose the chain steps come in countably many types, and each type is injective on the union of all blocks
  ≥ m + 1, for each vertex. Then μ_m(v, q) ≤ ℵ_0.
- (b) Call a tag *re-reading* if it sends a position that reads ξ to the coordinate ht_t(ξ) of a full block P_t with
  t ≥ lev(ξ, v). That coordinate reads ξ again. [F16] N2's tag and [RE] 3E.8C's jump are re-reading.
  - Assume rows with a full block P_t at every t ∈ J, t ≤ m as well as t ≥ m + 1. Every block ≥ m + 1 reads all of
    pred_b(v) (full reading).
  - Assume (H): every block ≥ m + 1 tags node 0 by a re-reading tag. 3E.8C and N2 satisfy (H), because they tag by
    level and tag all levels ≤ m.
  - Then the |J ∖ (m+1)| readings of node 0 end at ≤ |m| + 1 live endpoints.
  - Hence μ_m ≥ ℵ_m whenever |J ∖ (m+1)| ≥ ℵ_m.
- (c) So, under (H) on such rows, and if some c_0 has a live address:
  - the count fails at every m with |J ∖ (m+1)| ≥ ℵ_m;
  - no design with countably many injective step types exists at any m with |J ∖ (m+1)| > |m| + ℵ_0. For δ ≥ ω_1
    this includes every finite m.

  Choosing limit targets differently does not help, since ht_t(0) = 0 is the only re-reading coordinate of node 0
  in P_t.

*Proof.*
- (a) Induct on the length of the type sequence. Given v, the endpoint and the last type determine the previous
  point, and so on. So the map from positions to (endpoint, type sequence) is injective, and there are ℵ_0
  sequences.
- (b)
  - ρ(0, v) = 0 ([RE] 3E.8F), so node 0 is the least element of every pred_b(v) and sits at position 0 of every
    block. Its level is 1.
  - By (H) it is sent to ht_t(0) = 0 in a full block P_t (pred_t(0) = ∅), which again reads node 0. So its chain
    stays on position 0 of lower and lower blocks until it enters P_{≤m}.
  - The possible endpoints are position 0 of P_0 or of P_t with t ≤ m. They are Z-type for t ≤ m − 1. For t = m they
    are E-type, and live: b_m[β] = β × ω_m for β ∈ C_m ([G] 8.24A), and β ≥ 1, so b_m(0) ∈ D_β.
  - If |J ∖ (m+1)| ≥ ℵ_m, then ≥ ℵ_m readings fall into ≤ |m| + 1 ≤ ℵ_{m−1} endpoints.
    If every fibre had size ≤ ℵ_{m−1}, the total would be ≤ ℵ_{m−1} < ℵ_m. (m is a successor, so "< ℵ_m" means
    "≤ ℵ_{m−1}".)
- (c) The first bullet follows from (b) and 2G.2. For the second, (a) bounds the readings by ℵ_0·(|m| + 1), and (b)
  gives |J ∖ (m+1)| of them. ∎

*Scope (referee 7).* 2G.3 concerns rows with a full block at every index, which is 2F.3′ (d)'s fixed-point
situation. It does not concern FREE's rows, which have no block below j_0 (PORT P.3 stops there), so (H) fails
there for m < j_0.
- On FREE's rows, (S0) fails at every m ≤ j_0, because |P_0| = ℵ_{j_0} ≥ ℵ_m. The converse of 2G.2 then applies to
  the fold, with c_0 = 0.
- The count holds at every star level m ≥ j_0 + 1 (2G.4, PORT P.1).
- So with FREE's rows the count holds at every m ≥ 2 iff j_0 = 1, that is, iff δ < ω_2.
- Fixed points use windows, where node 0 is read nowhere (3H.1 (d)).

So 2G.3 shows that, under (H) on rows with a full block at every index, the injective form of 2F.3″ is
unavailable once |J| ≥ ℵ_1. It is a lower bound, not an obstruction to the port.

**Lemma 2G.4 (letters suffice) [PROVED].** Fix a star level m with (S0). Suppose that for each vertex v:
- (L1) *Chains.* Every chain from a block ≥ m + 1 is finite. Each step ζ_i ↦ ζ_{i+1} carries a letter λ_i from a fixed
  ground alphabet Λ_m with |Λ_m| ≤ ℵ_{m−1}. Given v, ζ_i is determined by (λ_i, ζ_{i+1}).
  - A chain may also stop at a *Z-slot*: a name from a fixed ground set N_m, |N_m| ≤ ℵ_m, instead of at a point.
    Given v, the name and the word λ_0⋯λ_{k−1} determine the position.
  - At most ℵ_{m−1} names are used by v.
- (L2) *First coordinates.* The c-part of a point (c, ζ) has address (ℓ, a). Here ℓ is a branch label from a fixed set
  of size ≤ ℵ_{m−1}, and a is an address in the sense of (L1), or a Z-slot name. Given v, ζ and ℓ, c is determined
  by a.
- (L3) *Types.*
  - Endpoints in Z(v), and all Z-slot names, are Z-type.
  - E-types are as in 2G.1. Each pull-back t belongs to ≤ 2 endpoints.

Let the address of a position be (endpoint or name, word), and let the address pair of (c, ζ) be (c-part, ζ-part).
Then:
- (a) given v, the address pair determines (c, ζ);
- (b) v has ≤ ℵ_{m−1} Z-type addresses, and fold_m(v) has ≤ ℵ_m possible values;
- (c) P_v(t) and P_v(s, t) each have ≤ ℵ_{m−1} slots and ≤ ℵ_m possible values, so both are coded injectively into
  ω_m. Hence P_v: D_β ∪ D_β² → ω_m is as in 8.24F;
- (d) 8.24G's conclusion u_x↾S = u_α↾S holds for every S ⊆ J_{xα} on which the following *x/α clause* holds:
  - every (c, ζ) ∈ S has the same address pair for x and α, naming the same point;
  - no endpoint used is dead (no stop above a height, no q ∈ P_m with b_m(q) ∉ D_{π_m(v)});
  - every E-type endpoint used lies in A with pull-back in J_{β′θ′};
  - the hypotheses of 8.24G on folds and patterns hold.

  Z-slot names need not lie in A.

*Proof.*
- (a) Invert the word letter by letter, by (L1), and then the branch, by (L2).
- (b) Count the Z-type addresses:
  - Z(v) has ≤ ℵ_{m−1} endpoints (S0). There are ≤ |Λ_m|^{<ω} ≤ ℵ_{m−1} words and ≤ ℵ_{m−1} names.
  - With the branch labels, v has ≤ ℵ_{m−1} Z-type c-parts and ζ-parts, and ≤ ℵ_{m−1} pairs.
  - All Z-type addresses lie in the fixed set 𝒜_Z = (P_base ∪ P_{≤m−1} ∪ N_m) × Λ_m^{<ω} × (labels), of size ℵ_m.
    (P_m has size ℵ_{m+1}, so it must be left out; E-addresses are indexed relative to t, as in PORT Q.5.)
  - fold_m(v) = ⟨h_v(m−1), a partial map from 𝒜_Z² into the values of u (ω_1 at most), with domain of size
    ≤ ℵ_{m−1}⟩. It has
    ≤ ω_m · ℵ_m^{ℵ_{m−1}} = ℵ_m values, by GCH, since ℵ_m is regular.
- (c) Count the slots of P_v(t) and P_v(s, t):
  - A pull-back t has ≤ 2 endpoints, hence ≤ ℵ_{m−1} E-addresses. Index them relative to t, by (endpoint number
    i < 2, word, label).
  - So P_v(t), the pairs (Z-type, E-type with pull-back t) in either order, has ≤ ℵ_{m−1} slots with names in
    𝒜_Z × 2 × Λ_m^{<ω} × (labels), a set of size ℵ_m.
    It has ≤ ℵ_m^{ℵ_{m−1}}·ω_1^{ℵ_{m−1}} = ℵ_m values.
  - P_v(s, t) has ≤ ℵ_{m−1} slots, with names in a set of size ℵ_{m−1} determined by (s, t). It has
    ω_1^{ℵ_{m−1}} = ℵ_m values.
  - A fixed ground injection codes each into ω_m.
- (d) This is 8.24G's proof.
  - Equal address pairs and the same point put (c, ζ) in the same slot for x and α.
  - Equal folds give h_x(m−1) = h_α(m−1), so Z(x) = Z(α).
  - A Z-type pair is read from the fold. A (Z, E) or (E, Z) pair is read from P(t) with t ∈ J. An (E, E) pair is
    read from P(s, t).
  - Nothing in this uses agreement at a Z-type endpoint, so names are admissible. ∎

*Remark.* 2F.3″ is the case of a countable Λ_m with no names; 3H.1 (a), (b) is that case. 3E.8C's records are
letters (block, kind), so Λ_m has size |δ| + ℵ_0. This is 2F.3′ (a)'s condition |δ| ≤ ℵ_{m−1}.

**Proposition 2G.5 (PORT's O3) [PROVED modulo PORT P.7′ with [COF] 5.1 (iii) (inversion), Q.3's X entry on the D_bad
copy values, P.7 (b), P.8's positions argument, (W1′), P.11 (a), Q.6 and Q.7; checked independently against PORT §Q (Q.3–Q.9, Corollary Q.9), which closes O3 in the same
form].** Let η = ℵ_δ be non-fixed with δ > ω, of any cofinality. Take m ∈ I_c.
- For cf δ ≥ ω_2 use PORT's rows Φ^{ρX} (Q.3). There X_v(b, ζ) = Φ(v)(κ̂_{L*}(ξ)), with L* = max(lev(ξ, v), j_0) < b. It
  is a sixth entry of the *copy values* at the blocks of D_bad, not only of the first components. The decoder is
  unchanged.
- For cf δ ≤ ω_1, D_bad = ∅ and Φ^ρ is used.
- First components are P.11's.

Then (L1)–(L3) hold, with the following letters and names.
- (a) *Letters.* Λ_m = J × (step kinds: standard, route, X, and the branch letters), of size ≤ |δ| + ℵ_0 ≤ ℵ_{j_0}
  ≤ ℵ_{m−1}. Each step is inverted given v (P.7′, [COF] 5.1 (iii)).
  - A standard step in block b: apply π_b⁻¹, then ρ̄(·, v)⁻¹ (injective on pred_b(v)), then ζ = ht_b(ξ).
  - A route step from block d to d′: ξ is the element of pred_{d′}(v) of height ht_{d′}(ξ), then ζ = ht_d(ξ).
  - An X-step: ξ is read off κ̂_{L*}(ξ) = ht_{L*}(ξ) inside pred_{L*}(v), then ζ = ht_d(ξ).
  - Slots are decoded by heights.
- (b) *First-coordinate Z-slots* (Zc, h), used when b(ζ) < lev(c, v) ≤ m − 1 (t = 0), with h = ht_{m−1}(c).
  - The names lie in {Zc} × ω_m.
  - c ∈ pred_{m−1}(v), so h < h_v(m−1), and v uses ≤ ℵ_{m−1} of them.
  - Decoding: c is the element of pred_{m−1}(v) of height h. ht_{m−1} is injective there, because
    pred_{m−1}(c) = pred_{m−1}(v) ∩ c (LIT-ρ (b), (c)).
  - The branch letter depends on b(ζ), which is known once ζ is decoded. This is why (L2) decodes c given ζ.
- (c) *Virtual node Z-slots.* The stop rule is Q.4's. Suppose the P.3-route reaches, in a block d ∈ D_bad with
  d ≥ m + 1, the position κ̂_d(ξ) with t = 0 and nb = ⊥ (the route cannot go on), and L = lev(ξ, v) ≤ m.
  - If L ≤ m − 1, the address ends at the name (Zv, word, ht_{m−1}(ξ)).
  - If L = m, one X-step goes to the E-type endpoint κ̂_m(ξ) ∈ P_m.

  Nodes of level ≥ m + 1 take standard steps, never route steps. So the rule depends on v alone.
  - The self point is excluded (referee 7). ζ = ht_d(v) reads v itself, with lev(v, v) = 0, and the name
    ht_{m−1}(v) would decode to nothing. It follows P.3's stop convention, and Q.3 sets X = 0 there.

  Check of (L1):
  - The names lie in Λ_m^{<ω} × ω_m, of size ℵ_m, and v uses ≤ ℵ_{m−1} of them.
  - Decoding: ξ is the element of pred_{m−1}(v) of height ht_{m−1}(ξ), its position in the full block P_d is
    ht_d(ξ), and then the word is inverted.
- (d) *The x/α clause off R^{fc} ∪ R^{nd}.* Here R^{nd} is Q.7's. It consists of the (c, ζ) ∈ J_{xα} for which either
  of the following meets R^{nd}_{pos} (Q.6):
  - ζ's chain;
  - the chain of the c-part, through ψ(c) if lev(c, ·) ≥ m + 1, or through κ̂_{b(ζ)}(c) if lev(c, ·) ≤ m and
    b(ζ) ≥ m + 1.

  The checks:
  - *The stop block is common.* Every node read along a common chain lies below w_ν, because (IK^κ) kills the nodes
    in [w_ν, x] (P.8). By (W1′), lev(ξ, x) ≤ m iff lev(ξ, α) ≤ m. So the two vertices take the same kind of step at
    each block, and they stop at the same d.
  - *At d.*
    - Both levels ≤ m − 1: the names agree, since ht_{m−1}(ξ) is intrinsic and the word is common.
    - Both levels = m: X-agreement gives the common E-endpoint κ̂_m(ξ) ∈ A ∩ P_m, whose pull-back lies in J
      (P.7 (b)).
    - Levels {m, i} with i ≤ m − 1: this is R^{nd}_{pos}.
  - *c-parts.* If both levels are ≤ m − 1, the Zc-slots agree (P.11 (a)).
    - P.11 (a) assumes that routes avoid D_bad. At cf δ ≥ ω_2, the chains of ψ(c) and κ̂_{b(ζ)}(c) can reach D_bad
      (referee 7's GAP in the first version).
    - These c-part chains are position chains, so the stop rule and the case analysis above apply to them. What
      fails is exactly Q.7's pair residue, which is part of R^{nd} as defined above. This is Q.7.
  - *Localisation* (Q.6 (b), (c)). For ζ ∈ R^{nd}_{pos}:
    - lev(w_ν, x) = m;
    - the stop node lies in pred_{m−1}(w_ν) ∪ pred_{m−1}(x);
    - |R^{nd}_{pos}| ≤ ℵ_{m−1}, and R^{nd}_{pos} = ∅ if w_ν <_{m−1} x.

So Lemma 2G.4 gives:
- PORT P.1 (b), (c)'s counts with the slot types;
- 8.24G's conclusion on J_{xα} ∖ (R^{fc} ∪ R^{nd}).

This is PORT's Corollary Q.9. The two derivations, made independently, agree on the names, the stop rule and the
residue. ∎

**Proposition 2G.6 (the count at cf η > ω with full blocks) [PROVED from 2G.4; the listed design properties are
hypotheses].** Let cf η = θ > ω, fixed or not. Take a hybrid design ([COF] 14.1; [RE] 3G.7):
- the full blocks 𝔉 number ≤ θ;
- the windowed blocks satisfy (D1);
- s_0 ≥ θ, and the star levels satisfy m − 1 ≥ s_0 + 1;
- for each star level m, every windowed block ≥ m + 2 is aligned (3G.7).

Let every full block z > m + 1 carry any tag rule whose step can be inverted, given v, from a letter (z, n) with n in
a fixed set of size ≤ ℵ_{m−1}. Let first coordinates satisfy (L2), with branch labels from a set of size ≤ ℵ_{m−1}
(3G.3′'s ψ and (n, ε, K), for instance). Examples of tag rules:
- 3G.7's ladder tag into the reserved pieces Q_{z,n} ⊆ P_{z_n}. From q_{z,n}(h), ξ is the element of pred_{z_n}(v) of
  height h, and the position is ht_z(ξ). This works at full blocks of cofinality ω.
- A κ̂-jump of 3E.8C's kind for the nodes of level ≤ m, with letter (z, lev) (≤ θ·|m + 1| letters), at full blocks
  of any cofinality, including cf z > ω.
  - It re-reads node 0 at every full block, but there are only ≤ θ < ℵ_m full blocks, so 2G.3 does not bite.
  - It is not injective. So it is safe for the slot count only: [COF] 12.3's closure, used for the agreement count,
    needs an injective step map.
- Whatever step leaves a reserved point, provided it can be inverted from (res, z, n). An example is a π_{z_n}-copy
  of its node.

Windowed steps carry the single letter std, with a unique predecessor by (D1). Then:
- Λ_m has size ≤ θ·ℵ_{m−1} + ℵ_0 = ℵ_{m−1} (θ ≤ ℵ_{s_0} < ℵ_{m−1});
- (S0) holds by 2G.1, with |P_pre| = ℵ_{s_0+1} ≤ ℵ_{m−1};
- so 8.24F's counts hold at every star level, by 2G.4.

*Proof.* Within each letter, the inverse is unique:
- std, by (D1) and the injectivity of ρ̄(·, v) and π_b;
- (z, n), by the stated invertibility.

Chains are finite, because the blocks decrease. The alphabet bound uses |𝔉| ≤ θ ≤ ℵ_{s_0}. ∎

*Consequences.*
- *8.24F's slot count for 3G.7's design is settled.* README 7.17's agreement count for the modified full blocks
  ([COF] 12.3's closure) is a different count. It is settled in §2H (2H.3, 2H.4, 2H.7).
- *A precaution, not needed for the count* (referee 7).
  - Reserved points in P_{m−1} or P_m are typed as Z- or E-endpoints by 3G.3′, so the count does not need a side
    condition.
  - To keep the reserved values apart from the E-tags, which cover all of P_{m−1} ∩ ω_m and all of P_m, one may
    take z_n ∉ I ∪ (I − 1).
  - This is possible, because gaps ≥ 3 leave a free successor below every limit.
- *Full blocks of cofinality > ω (Residue 1) are not a slot-count problem.* The slot count holds for any invertible
  tag there, even one with ℵ_{m−1} values. The obstruction is the ω-valued common address (G2; 3G.7's Fodor remark; PORT P.13).
  This belongs to the x/α clause.
- The same holds for the first coordinates (Residue 2; PORT R^{fc}): 3G.7's I-tag with values in θ would be
  count-safe, but it is not ω-codable.
- At cf > ω, the open items are:
  - for the pull-back, the x/α-clause items R^{fc}, R^{nd}, Residues 1 and 2;
  - for hybrid rows with modified full blocks, README 7.17's agreement count, now settled in §2H.

**2G.7 Cross-check of the telescoped design [PROVED; = PORT P.10 (a)–(c), derived independently].** Take N2's tag at
successor blocks and countable ω-coded target sets T_i at limit blocks. A star level m has no route stop above m at
any limit block i > m + 1 iff T_i ∩ [m, i) ≠ ∅. A target m gives a common endpoint in P_m (referee 7: the first
version had [m + 1, i)). A set M of such levels that is cofinal in δ exists iff every limit
i < δ of uncountable cofinality meets M boundedly. That is possible iff cf δ ≤ ω_1.
- If cf δ = ω, take M of type ω.
- If cf δ = ω_1, take M of type ω_1. Its proper initial segments are countable.
- If cf δ ≥ ω_2, the supremum of the first ω_1 elements of M is a bad limit below δ.

So the 3E.8D (c) analogue for nodes is PORT's P.10, with D_bad as above. It is not repeated here.

**2G.8 What this changes in §2F.**
- 2F.3″'s HOPE is settled, in the form of 2G.4: letters from an alphabet of size ≤ ℵ_{m−1} suffice, and injectivity
  is the countable case. It is realised by:
  - 3H.1 at cf-ω fixed points;
  - PORT P.1 with 2G.5 at non-fixed η;
  - 2G.6 for hybrid designs at cf > ω.
- The count failures found are two. One is 2G.3's, under (H), on rows with a full block at every index. The other
  is (S0)'s failure at m ≤ j_0 on FREE's rows. Both lie below the star levels in use.
- The x/α clause (the 3E.8D (c) analogue) is open exactly at:
  - R^{fc};
  - R^{nd};
  - 3G.7's Residues 1–2;

  each with cf > ω. README 7.17's agreement count for 3G.7's modified full blocks is settled in §2H.

### 2H. README Lemma 7.17 for modified full blocks at cofinality θ > ω

*Added 1 Jan 2027, 20:25–21:30 CET, at the coordinator's request.*

*The question: at singulars of cofinality θ > ω, does the agreement count of the sixth package's README Lemma 7.17
([H] = ../../p1175h/README.md; [COF] 15.1) survive when the full blocks are modified? Three modifications are in play:*
- *REPLY 3G.7's ladder tag, with z_n ∉ I ∪ (I − 1);*
- *κ̂-jumps, used for the nodes of level ≤ m;*
- *full blocks of cofinality > ω.*

*If the count does not survive, say where non-injective κ̂-jumps break it and what replacement keeps both the count
and the x/α clause. The x/α residues themselves belong to p1175guess (O1) and p1175port (O2).*

**Answer in brief.**
- *7.17 survives every modification considered.* There are three reasons, one for each way a tag can enter the rows.
  - If the old copy component is kept and the tag is an extra entry, stripping gives 7.17 verbatim (2H.2).
  - If the copy is replaced by 3G.7's ladder step, [COF] 12.3's injective closure still applies (2H.3).
  - If the copy is replaced by a non-injective exact-level read (a κ̂-jump without level code), 12.3's
    bounded-fibre variant applies (2H.4). The fibre of a target is ≤ |Z| + 1 ≤ θ < ℵ_m. (PORT's X is an extra entry,
    so it falls under stripping.)
- *When non-injective reads break it (2H.5).* Never, in a design in which 7.17 holds.
  - (a) needs only (D3), |Z| < η.
  - (b) needs only |Z| ≤ ℵ_m.
  - Both are already needed for 7.17's own full-block Inc term.

  Full-reading rows at fixed points (|Z| = η) violate (D3) anyway. The remaining obstruction to κ̂ with a level code
  is implementability (G2), not the count.
- *A device that keeps count, agreement and most of the x/α clause (2H.6).* Use PORT's X entry and its stop rule
  (Q.3–Q.4) at the hybrid full blocks:
  - lev ≤ m − 1: a virtual Z-slot;
  - lev = m: an X-step to κ̂_m(ξ) ∈ P_m;
  - lev ≥ m + 1: a standard step.

  It satisfies 2G.4 and 2H.2. At full blocks of *every* cofinality, it reduces 3G.7's Residue 1 to the mixed case
  {m, i}. By (W1), that case forces lev(w_ν, x) = m, and it is empty when w_ν <_{m−1} x. This is PORT's O2 form.
  **For relay:** (Clean^{nd}) at hybrid fixed points has the *same form* as PORT's O2. To settle it there, a capture
  with w_ν <_{m−1} x must be established separately at hybrid fixed points, where the ladder has type η and
  cf α = θ.
- At cf-ω full blocks, 3G.7's ladder gives the x/α clause with no residue (2H.3 (c)).
- *The recommended design (2H.7).* Use (T1) at the cf-ω full blocks and the X-device at the cf > ω full blocks. It
  keeps 7.17, by an injective closure, and 8.24F's slot count. Its only node residue is R^{nd}_Z, at the cf > ω full
  blocks.

**Setting 2H.0** ([H] §7.6 = [COF] 15.0; Lemma 6.8; Theorem 6.7).
- η ∈ F with θ = cf η > ω, s_0 ∈ [θ, η), J = (s_0, η) and j_0 = s_0 + 1.
- Lemma 6.8's hybrid design: intervals I_ν, windowed blocks with starts st, and full blocks Z = {c_λ : λ < θ a
  nonzero limit}, so |Z| ≤ θ.
- Theorem 6.7's rows are as follows:
  - R_b(v)(ζ) = 2·Φ(v)(π_b(ρ̄(ξ, v))) + 1 below the height, where ξ is the ζ-th element of X_b(v); X_z(v) =
    pred_z(v) for z ∈ Z;
  - R_b(v)(ζ) = 2·d^b_ζ(v) above the height;
  - (D1): the π_b have disjoint ranges.
- Lemma 7.17's proof:
  - A_0 is the uncontrolled part. Its *full-block term* is the set of positions in full blocks z ≥ l whose node lies
    in Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)}. There are ≤ ℵ_l of them per block, so ≤ |Z|·ℵ_l in all.
  - The copy map f(b, ζ) = π_b(ρ̄(ξ, u)) is injective on A ∖ A_0 and points to earlier blocks.
  - [COF] 12.3 then gives |A| ≤ ℵ_0·|A_0|. This yields (a) |agree| ≤ ℵ_0·(ℵ_{U′(l)+1} + |Z|·ℵ_l), and (b) ≤ ℵ_m
    for star pairs with |S_{xα}| ≤ ℵ_m.
- [COF] 12.3's variant: if |f^{−1}{t}| ≤ μ for all t (μ infinite), then |A| ≤ μ·|A_0|.
- Star levels m are as in 3G.7: one m_ν per interval, m − 1 ≥ s_0 + 1, and every windowed block ≥ m + 2 aligned at
  m. The pair is (x, α) with lev(x, α) = m + 1.

**2H.1 The three modifications, made precise.** A modified full block z keeps the upper range (d^z-colours) and the
parity convention. Below the height, the position ζ reads ξ = ξ^{v,z}_ζ ∈ pred_z(v). Put L = lev(ξ, v) < z, which
is a successor or 1 (z is a limit), and L* = max(L, j_0) < z.
- (T1) *Ladder* (3G.7; cf z = ω).
  - Fix a ladder z_0 < z_1 < ⋯ → z with z_n ∈ J* ∖ (I ∪ (I − 1)).
  - Fix pieces Q_{z,n} ⊆ P_{z_n}, pairwise disjoint and disjoint from every π-range, of size ℵ_{z_n+1}. Fix
    injections q_{z,n}: ω_{z_n+1} → Q_{z,n}.
  - The pieces exist by Lemma 6.8's (D1) allocation, as in 3G.7. A block P_j receives ≤ |Z|·ℵ_0 ≤ θ new demands of
    size ℵ_{j+1}, on top of ≤ ℵ_{j+1} old ones. The demand of π_z disappears at the (T1) blocks.
  - Let n be least with L ≤ z_n. Then

      R^{T1}_z(v)(ζ) = 2·⟨0, E^z_v, n, Φ(v)(q_{z,n}(ht_{z_n}(ξ))), τ_v(z, ζ)⟩ + 1.

    The copy component is 0, as in 3G.7.
- (T2) *Exact-level read replacing the copy* (κ̂ without a level code; any cf z):

      R^{T2}_z(v)(ζ) = 2·⟨Φ(v)(κ̂_{L*}(ξ)), E^z_v, τ_v(z, ζ)⟩ + 1, with κ̂_{L*}(ξ) = ht_{L*}(ξ) ∈ P_{L*}.

  With a level code ⟨…, L, …⟩ added, this is 3E.8C's jump. It is implementable only where the levels are countable
  (G2).
- (T3) *Tags as extra entries* (3E.8A's and PORT Q.3's form; any cf z):

      R^{T3}_z(v)(ζ) = 2·⟨Φ(v)(π_z(ρ̄(ξ, v))), E^z_v, tags, τ_v(z, ζ)⟩ + 1.

  Here the tags are any values Φ(v)(c) at coordinates c in earlier blocks, determined by (v, z, ζ): a ladder entry,
  an exact-level read X, or 3G.7's entry.

*Uniform code (referee 8).* Recode every copy value, windowed or full, as 2·⟨a, r⟩ + 1. Here a is the value at the
copy target, and r is the tuple of extra entries, padded with zeros where there are none (as PORT Q.3 does with
X ≡ 0).
- Since ⟨·, 0⟩ is injective, this changes no agreement of Theorem 6.7's rows.
- The decoder is defined by recursion on values: p(2n) = 2n and p(2·⟨a, r⟩ + 1) = 2·p(a) + 1.

**Lemma 2H.2 (stripping: (T3) keeps 7.17 verbatim) [PROVED; this is [RE] 3E.8B (i) / PORT Q.3's argument].** With
(T3) at some or all full blocks, and the windowed blocks unchanged, let p be the decoder. By induction on the block,
p(Φ^{T3}(v)(ζ)) = Φ(v)(ζ) for every coordinate ζ. So agree(Φ^{T3}(u), Φ^{T3}(v)) ⊆ agree(Φ(u), Φ(v)), and Lemma 7.17
(a), (b) hold for Φ^{T3} with the same bounds.

*Proof.* The code ⟨·⟩ is injective, and the first entry of a (T3) value is the old copy target's value in Φ^{T3}. By
induction it decodes to the old value. Upper values are unchanged. ∎

**Lemma 2H.3 (the ladder replacing the copy: (T1)) [(a), (b) PROVED from [COF] 12.3, (D1), the disjointness of the
pieces, and LIT-ρ; (c) PROVED modulo (IK) and 3G.4's first clause].** Use (T1) at the full blocks of cofinality ω, and Theorem 6.7's rows elsewhere. Let u < v be an H-edge of
level l.
- (a) Let ζ ∈ A lie in a full block z ≥ l, below both heights. Then the node ξ is common. If the n's of u and v
  differ, the values differ. If they agree, then f(z, ζ) := q_{z,n}(ht_{z_n}(ξ)) lies in A, in the earlier block P_{z_n}.
  - Neither the self point nor Inc needs an exception. The target depends only on ξ and n, and ξ ∈ pred_{z_n}(u) ∩
    pred_{z_n}(v) because L ≤ z_n for both.
- (b) f, extended by Theorem 6.7's copy map on the windowed blocks, is injective on A ∖ A_0′. Here A_0′ is A_0 without
  its full-block term for the (T1) blocks.
  - Within z, distinct ξ with equal n have distinct z_n-heights, and distinct n give disjoint pieces.
  - Across blocks, the pieces are pairwise disjoint and disjoint from the π-ranges.
  - So [COF] 12.3 gives |A| ≤ ℵ_0·|A_0′| ≤ ℵ_0·|A_0|, and Lemma 7.17 (a), (b) hold.
- (c) *The x/α clause at (T1) blocks.* Let (x, α) have level m + 1, and take ζ ∈ A in a (T1) block z > m + 1 with a
  common node ξ < w_ν. Nodes in [w_ν, x) are killed by (IK) (3G.7). The self point, where α reads x, is separated by
  parity.
  - By (a), the next point q = q_{z,n}(ht_{z_n} ξ) is common and lies in A.
  - Above both z_n-heights, d^{z_n} separates (lev(x, α) = m + 1 ≤ z_n when z_n ≥ m + 1). Between the heights,
    parity separates. So q lies below both heights.
  - If z_n ≥ m + 1, q is a point of A in a block ≥ m + 1, and 3G.4's first clause applies to it (it holds verbatim in
    the hybrid, by 3G.7).
  - If z_n ≤ m, q is an endpoint. Since z_n ∉ I ∪ (I − 1), z_n ≤ m − 2, so q ∈ P_{<m−1} ⊆ Z(v) is Z-type,
    whatever the heights.
  - For the slot count, the step carries the letter (z, n) and is invertible: q gives (z, n) (disjoint pieces) and
    ht_{z_n}(ξ); then ξ is the element of pred_{z_n}(v) of that height, and ζ = ht_z(ξ). Nothing in P_{z_n} other
    than this step points into Q_{z,n}.

  So the (T1) blocks join Clean^W's first clause with no residue. This settles the "SKETCH" of 3G.7 on the count and
  agreement side. ∎

*Proof of (a).* Below both heights, ρ(u, v) < ω_l ≤ ω_z, so u <_z v and pred_z(u) = pred_z(v) ∩ u ([F] 4.1 (iii)). The
ζ-th nodes coincide. The 5-code is injective, so equal values give equal n and equal entries
Φ(u)(q) = Φ(v)(q), with q = q_{z,n}(ht_{z_n} ξ). Also ht_{z_n}(ξ) = otp pred_{z_n}(ξ) is intrinsic. ∎

**Lemma 2H.4 (non-injective exact-level reads: (T2)) [PROVED from [COF] 12.3's bounded-fibre variant, (D1), LIT-ρ
(a)–(c)].** Use (T2) at some or all full blocks, and Theorem 6.7's rows elsewhere. Let u < v be an H-edge of level l,
and A = agree.
- (a) Let ζ ∈ A lie in a full block z ≥ l, below both heights, with common node ξ.
  - If lev(ξ, u) = lev(ξ, v) =: L, put f(z, ζ) := κ̂_{L*}(ξ). It lies in A and in the earlier block P_{L*}.
  - If the levels differ, then ρ(ξ, u) ≠ ρ(ξ, v). So ρ(ξ, u) ≤ ρ(u, v) (LIT-ρ (b), (c)), and ξ lies in
    Inc_ρ := {ξ < u : ρ(ξ, u) ≤ ρ(u, v)}, of size < ℵ_l (LIT-ρ (a)). Put these positions into A_0. There are
    ≤ |Z|·ℵ_l of them. This term has the size of the old full-block term (which is defined with ρ̄), and replaces it
    at (T2) blocks.
- (b) *Fibres.* Let t ∈ P_k. Its preimages under f are of three kinds:
  - at most one copy preimage (the π-ranges are disjoint, and ρ̄(·, u) and π_b are injective);
  - exact-level preimages, which exist only if k = L* for their node, with ξ the element of pred_k(u) of height t.
    That node is unique, and each full block has ≤ 1 position reading it. So there are ≤ |Z| of them;
  - nothing else.

  So |f^{−1}{t}| ≤ |Z| + 1 ≤ θ.
- (c) By the bounded-fibre variant, |A| ≤ (θ + ℵ_0)·|A_0|.
  - For (a) of 7.17: U′(l) ≥ s_0. (If l > s_0, then st(l) < l gives U(l) ≥ l > s_0; otherwise U′(l) = s_0.) Also
    s_0 ≥ θ, so θ < ℵ_{U′(l)+1}, and the bound ℵ_0·(ℵ_{U′(l)+1} + |Z|·ℵ_l) is unchanged.
  - For (b) of 7.17 at a star pair, θ < ℵ_m gives |A| ≤ ℵ_m, and [E] 8.2 bounds J_{xα} as before. ∎

*Remark.* The same proof covers (T2) with a level code (3E.8C's form, where the levels are countable). The fibre
bound uses only that one node is read at most once per full block.

**2H.5 When non-injective reads break 7.17 [PROVED, except the two marked remarks].** By 2H.4 (b), every fibre is
≤ |Z| + 1. The bounded-fibre closure gives |A| ≤ (|Z| + ℵ_0)·|A_0|.
- 7.17 (a) survives whenever |Z| < η, which is Lemma 6.8's (D3). Then the product is < η.
- 7.17 (b) survives whenever |Z| ≤ ℵ_m. It fails only for fibres > ℵ_m.

Both conditions are already needed for 7.17 *without* tags, because of its full-block term |Z|·ℵ_l. So
non-injective exact-level reads never break 7.17 in a design in which 7.17 holds. Their non-injectivity costs nothing
beyond the old Inc term.
- The only designs where it would matter violate (D3). An example is full-reading rows at a fixed point, |Z| = η.
  These are excluded for other reasons as well (2F.3′ (d), 2G.3, [COF] §13).
  - [Conditional remark.] There, if some H-edge agrees at κ̂_{j_0}(0), with equal E- and τ-entries at the node-0
    positions, then under (T2) it agrees at η positions.
- [SKETCH.] At non-fixed η with FREE's rows (every block full, |J| = |δ| ≤ ℵ_{j_0}), the fibre is ≤ |δ| + 1. The same
  argument should give F.1's analogue for (T2). I have not re-run F.1's proof with (T2).

**2H.6 The X-device at hybrid full blocks: count, agreement, and the x/α clause up to the mixed case [(a), (b)
PROVED; (c) PROVED modulo (W1), (W1′), (IK) and 3G.4's first clause; (d) SKETCH].** Use (T3) at every full block
z ∈ Z, with the single tag X_v(z, ζ) = Φ(v)(κ̂_{L*}(ξ)), as in PORT Q.3. Fix a star level m. Addresses, per vertex,
at a full block z > m + 1, for a position below the height reading ξ ≠ v (the self point follows 3G.7's convention
and is killed by (IK)):
- lev(ξ, v) ≥ m + 1: the standard step π_z(ρ̄(ξ, v)), with letter (std, z);
- lev(ξ, v) = m: the X-step to κ̂_m(ξ) ∈ P_m (an E-type endpoint), with letter (X, z);
- lev(ξ, v) ≤ m − 1: stop at the virtual Z-slot (Zv, z, ht_{m−1}(ξ), word).

Windowed blocks keep 3G.3′'s addresses. Aligned blocks ≥ m + 2 read no node of level ≤ m + 1, and block m + 1 reads
only nodes of level m + 1.
- (a) *Agreement.* 7.17 holds verbatim, by 2H.2.
- (b) *Slot count.* (L1)–(L3) of 2G.4 hold, so 8.24F's counts hold at every star level.
  - The letters are {std} ∪ Z × {std, X}, of size ≤ θ + ℵ_0 ≤ ℵ_{m−1}.
  - The names lie in Z × ω_m × Λ^{<ω}, with ≤ θ·ℵ_{m−1}·ℵ_{m−1} = ℵ_{m−1} per vertex.
  - Decoding is by heights: ξ ∈ pred_{m−1}(v), respectively pred_m(v), then ζ = ht_z(ξ).
  - First coordinates use 3G.3′'s or PORT P.11's branches. Their labels, including 3G.7's I-tag values < θ, number
    ≤ θ. So they are count-safe, whether or not they are ω-codable.
- (c) *The x/α clause at full blocks.* Let (x, α) have level m + 1, and take ζ ∈ A in a full block z > m + 1.
  - ζ is below both heights (d^z and parity). Its node ξ is common, and ξ < w_ν by (IK).
  - By (W1′), lev(ξ, x) ≥ m + 1 iff lev(ξ, α) ≥ m + 1, and then ρ̄(ξ, x) = ρ̄(ξ, α). So the standard step is common
    and stays in A (first entry).
  - Both levels ≤ m − 1: the same virtual slot. ht_{m−1}(ξ) is intrinsic and ξ ∈ pred_{m−1}(x) ∩ pred_{m−1}(α).
  - Both levels = m: X-agreement gives the common endpoint κ̂_m(ξ) ∈ A ∩ P_m, whose pull-back lies in J (3E.8B (ii)
    in 3G's form).
  - Levels {m, i}, i ≤ m − 1: this is the residue. Let R^{nd}_Z(x, α) be the set of ζ ∈ A in blocks ≥ m + 1 whose
    common chain reaches a full block z > m + 1 at a node with levels {m, i}. PORT's P.12 / Q.6 (b) proof applies
    word for word, because (W1) is cofinality- and design-free. Hence:
    - lev(w_ν, x) = m;
    - ξ ∈ pred_{m−1}(w_ν) ∪ pred_{m−1}(x);
    - |R^{nd}_Z| ≤ ℵ_{m−1};
    - R^{nd}_Z = ∅ whenever w_ν <_{m−1} x.
- (d) *First coordinates* (3G.7's Residue 2). PORT P.11's components (t, T, X) read only walk data, heights and
  the block b(ζ) of the second coordinate. So they can replace 3G.2's I-tag branch in F^W, which is not ω-codable at
  cf > ω. The target is R^{fc} ∪ R^{nd}_{Z,pair}. Here R^{nd}_{Z,pair} is the Q.7-style pair residue: the first
  coordinates whose c-part chains, through ψ(c) or κ̂_{b(ζ)}(c), enter R^{nd}_Z.
  - *Closing argument* (referee 8). Let t = 1 and b = b(ζ) ≥ m + 1. T-agreement puts κ̂_b(c) = ht_b(c) in A.
    - If b is an aligned windowed block, then d^b and parity force κ̂_b(c) below both heights. So it is a point of A
      in a block ≥ m + 1, and 3G.4's first clause applies.
    - If b is a full block, κ̂_b(c) is the position reading c, and the full-block rules of (c) apply.
    - Inversion uses ht_b(c), with c ∈ pred_b(v). It does not use the node that the window reads there.
    - The other cases are P.11 (a)'s: b ≤ m gives an endpoint; t = 0 gives Zc, X or R^{fc}; lev ≥ m + 1 gives ψ,
      by (W1′).
  - Label: SKETCH. The argument looks complete, but it has not been refereed in this form, and the interaction with
    3G.2's other F^W entries has not been re-checked.

*Proof of (c), mixed case.*
- ρ(ξ, α) = ρ(ξ, w_ν) by (W1). The levels differ, so ρ(ξ, x) ≠ ρ(ξ, w_ν). Subadditivity then puts both values
  ≤ ρ(w_ν, x) < ω_m, because w_ν <_m x.
- The level-m one is ≥ ω_{m−1}, since m is a successor. So ρ(w_ν, x) ≥ ω_{m−1}, that is, lev(w_ν, x) = m.
- The vertex of level ≤ m − 1 has ξ in its pred_{m−1}. So ξ lies in pred_{m−1}(w_ν) (using pred_{m−1}(α) ∩ w_ν) or in
  pred_{m−1}(x). Each has size ≤ ℵ_{m−1}, and each node is read at most once per full block. So there are
  ≤ θ·ℵ_{m−1} mixed reads.
- Each mixed read is reached by ≤ |Λ|^{<ω} ≤ ℵ_{m−1} chains, since a word determines the position (2G.4 (a)). So
  |R^{nd}_Z| ≤ ℵ_{m−1}. ∎

*What this means for the residues (relay).*
- At hybrid fixed points, 3G.7's Residue 1 (cf > ω full blocks) and the cf-ω full blocks without a ladder both
  reduce to R^{nd}_Z. This has the same form and localisation as PORT's R^{nd} (O2). So one device or capture that
  settles O2 (for instance (O1a), (Cap^{sel}) with w_ν <_{m−1} x) settles both.
- The (T1) ladder remains the better choice at cf-ω full blocks, since it has no residue (2H.3 (c)). The X-device is
  needed only at cf z > ω.
- Residue 2 would become R^{fc} ∪ R^{nd}_{Z,pair} by 2H.6 (d), which is SKETCH.

**Proposition 2H.7 (the recommended design) [PROVED from 2H.3, 2H.6 (b), (c), [COF] 12.3 and (D1); the x/α part
modulo (W1), (W1′), (IK) and 3G.4's first clause; added after referee 8, at its suggestion (fix 8), and not
refereed separately].** Use (T1) at every full block of cofinality ω. Use (T3) with the
single tag X at every full block of cofinality > ω, with the uniform code. Keep Theorem 6.7's windowed blocks. Then:
- (a) 7.17 (a), (b) hold, by 12.3's *injective* closure.
  - f is the ladder step at the (T1) blocks, and the first-entry copy π_b(ρ̄(ξ, u)) elsewhere.
  - At the (T3) blocks, f uses the copy. Agreement of values gives agreement of first entries, so f(ζ) ∈ A for
    coherent ξ. The Inc positions of those blocks stay in A_0, as in 7.17.
  - f is injective: the pieces are pairwise disjoint and disjoint from the π-ranges, and (D1) holds.
  - A_0 ⊆ 7.17's A_0.
- (b) 8.24F's slot count holds at every star level, by 2G.4.
  - The letters are std, (z, n) at (T1) blocks, and (std, z), (X, z) at (T3) blocks: ≤ θ + ℵ_0 ≤ ℵ_{m−1} of them.
  - The names are the virtual slots of 2H.6.
- (c) At the full blocks, the x/α clause holds except at R^{nd}_Z restricted to the cf > ω blocks. That set has the
  localisation of 2H.6 (c). The (T1) blocks contribute no residue (2H.3 (c)).

*Proof.* (a) is 12.3, with the two injectivity facts of 2H.3 (b), and with 7.17's own treatment of the copy blocks.
The X entries at (T3) blocks are not used by f, so their non-injectivity is irrelevant. (b) and (c) combine 2H.3 (c)
and 2H.6 (b), (c) block by block. Each chain step is one of the listed kinds. ∎

## 3. Backup, the L[K] line: Komjáth's poset at ω_m and Theorem A

Work in W ⊨ GCH. Let m ≥ 1 and let X ∈ W be a graph on ω_{m+1} satisfying **(CI)**: X↾δ is countably chromatic for
every δ < ω_{m+1}.

**Definition 3.1** ([Ko92] Thm 4 with ω_2, ω_3 replaced by ω_m, ω_{m+1}).
- A condition is p = (s, f, θ, F) with:
  - s ∈ [ω_{m+1}]^{<ω_m};
  - f: [s]² ∩ X → ω_m;
  - θ < ω_m;
  - F: s × θ → ω, with F(x, α) ≠ F(y, α) whenever xy ∈ X and f(xy) ≤ α < θ.
- The order: p′ ≤ p iff s′ ⊇ s, f′↾[s]² = f, θ′ ≥ θ and F′ ⊇ F.
- **Restriction**: p|δ = (s ∩ δ, f↾[s∩δ]², θ, F↾(s ∩ δ) × θ). It is a condition with p ≤ p|δ.
- p and q are **function-compatible** if f^p ∪ f^q and F^p ∪ F^q are functions.

**Lemma 3.2 [PROVED].**
- (a) *Direct extension ([Ko92]).* If θ^p = θ^q and p, q are function-compatible, then p ⊕ q is a common extension.
  Here p ⊕ q = (s^p ∪ s^q, f^p ∪ f^q ∪ f_new, θ, F^p ∪ F^q), where f_new = θ on the X-edges between s^p ∖ s^q and
  s^q ∖ s^p.
  - For old edges the F-clause is inherited; for new ones it is vacuous below θ.
  - p ⊕ q ≤ p, since new pairs have an end outside s^p.
  - Conversely, if θ^p = θ^q and p ∥ q, then p, q are function-compatible.
- (b) 𝕂 is < ω_m-closed: take unions.
- (c) 𝕂 is ω_{m+1}-Knaster and |𝕂| = ℵ_{m+1}.
  - Thin to a Δ-system (GCH: ℵ_m^{<ℵ_m} = ℵ_m), then make θ, f↾[root]² and F↾root × θ constant (ℵ_m choices).
    Then use (a).
  - Cardinals, cofinalities and GCH are preserved.
- (d) *Density.*
  - Vertices: add y with f(xy) = θ and F(y, ·) = 0.
  - Columns: for η > θ use F(x, α) = g(x) on [θ, η), where g properly ω-colours X↾s. It exists by (CI), since s is
    bounded.
- (e) x ↦ F_x = ⋃_{p∈G} F(x, ·) is a homomorphism X → EH(ω_m, ω), with agree(F_x, F_y) ⊆ f(xy) < ω_m. ∎

**Theorem A [PROVED modulo [F] 6.2, 6.3 (LIT-LHR), 9.2].** Let W = L[K], m ≥ 1, X = G^{(m)}, and let G be
𝕂(X, ω_m)-generic. In W[G]: χ(G^{(m)}) = ℵ_{m+1}, G^{(m)} → EH(ω_m, ω), and f_m = ℵ_{m+1}.

*Proof.* Let p_0 ⊩ "Ḣ: ω_{m+1} → ω_m is a proper colouring of X".
1. *Decisions and sets.* For each γ choose q(γ) ≤ p_0 and i(γ) with q(γ) ⊩ Ḣ(γ) = i(γ). Put
   A_{r,i,θ} = {γ : i(γ) = i, θ^{q(γ)} = θ, q(γ) ∥ r}.
   "Positive" means: for every ε some t in the set has t > ε and min C_t > ε ([Q] §2).
2. *Bad conditions ([Ko92]'s c(q)).*
   - Bad_{θ,i} = {r : θ^r = θ, A_{r,i,θ} not positive}, with witnesses ε(r).
   - 𝒜_{θ,i} is a maximal antichain of Bad_{θ,i}, of size ≤ ℵ_m.
   - g(m) = sup of all ε(a) + 1, which is < ω_{m+1}.
3. *The model.* Apply [F] 9.2 with x ∋ all of the above and g. Let M = M′^{(m)} and δ = χ(m). Then M ≺ H(θ*),
   ω_m ⊆ M, |M| = ℵ_m, cf δ = ω_m and min C_δ > g(m).
4. *Closure of M.*
   - M ∩ ω_{m+1} = δ: every β ∈ M is covered by a surjection from ω_m in M.
   - Every condition r with s^r ⊆ δ lies in M. Indeed s^r ⊆ β < δ for some β ∈ M, since cf δ = ω_m. The conditions
     with s ⊆ β are ℵ_m many (GCH), and that set lies in M.
   - Conversely, r ∈ M implies s^r ⊆ δ.

   (No "closed" variant of 9.2 is needed.)
5. *The top's data.* r_0 = q(δ)|δ ∈ M, θ = θ^{q(δ)}, i = i(δ), A = A_{r_0,i,θ} ∈ M.
6. *A is positive.* Otherwise r_0 ∥ a for some a ∈ 𝒜_{θ,i} ⊆ M, and s^a ⊆ δ.
   - The common domain of q(δ) and a is inside s^{r_0}, so q(δ) ∥ a (3.2(a)).
   - Then δ ∈ A_{a,i,θ} with δ > min C_δ > ε(a), which is a contradiction.
7. *Capture.* Lift A to Ā on I_{m−1} ([Q] Prop 2, with its referee fix). By 9.2(e) and (c), γ := t_ζ(m) ∈ A ∩ N_δ.
8. *A monochromatic edge.* γ < δ, so q(γ) ∈ M and s^{q(γ)} ⊆ δ.
   - q(γ) ∥ r_0 with equal θ, so q(γ) and q(δ) are function-compatible.
   - q(γ) ⊕ q(δ) ≤ p_0 forces Ḣ(γ) = Ḣ(δ) on the edge {γ, δ}. ∎

*Remarks.*
- Only (Cap_m) is used: a top of cofinality ω_m at coordinate m, with diagonal capture at block m − 1.
- At m = 2 this reproves [Ko92] Thm 4 with G^{(2)} of L[K].
- No clash with [Q] Cor 3.2, which concerns SCP in the extension.
- [HOPE, unchecked] Komjáth's own ◇-in-□ proof generalises from L.

## 4. Preservation lemmas

**Lemma 4.1 [PROVED].** Let X ∈ V.
- (a) (T1, [T] 1.1.) A forcing with a dense subset of size ≤ μ gives χ^V(X) ≤ μ·χ^{V[G]}(X).
- (b) (*Linked T1.*) The same holds if ℙ = ⋃_{ξ<μ} ℙ_ξ with each ℙ_ξ pairwise compatible.
  - Colour y by (ξ, α_y), where p_y ∈ ℙ_ξ decides ċ(y) = α_y.
  - Adjacent vertices with one colour have compatible deciders, which is a contradiction.

**Lemma 4.2 (Lemma R) [PROVED].** Let m ≥ 1, let |𝔸| ≤ ℵ_{m+1}, let 𝔹 be ω_{m+1}-strategically closed (the game of
length ω_{m+1}), and let Ẋ be an 𝔸-name for a graph on ω_{m+1}. If ⊩_𝔸 χ(Ẋ) > ℵ_m, then ⊩_{𝔸×𝔹} χ(Ẋ) > ℵ_m.
(𝔸 trivial: ω_{m+1}-strategically closed forcing preserves χ(X) > ℵ_m for graphs on ω_{m+1}.)

*Proof.* Let (a_0, b_0) ⊩ "τ: ω_{m+1} → ω_m is proper".
1. List the tasks (a, η) ∈ (𝔸↾a_0) × ω_{m+1} in type ω_{m+1}.
2. Along one play in 𝔹, player I's move at task (a_ξ, η_ξ) is b′, where (a′, b′) ≤ (a_ξ, b_ξ) decides τ(η_ξ) = k.
   Record (a′, η_ξ, k). II plays at limits.
3. Let σ be the 𝔸-name "σ(η) = k iff some recorded (a′, η, k) has a′ ∈ G_𝔸".
   - *Function:* two records for η with a′, a″ ∈ G_𝔸 are forced together by (a‴, later b).
   - *Total:* every (a, η) is a task.
   - *Proper:* a monochromatic edge would be forced by (a‴, later b), against (a_0, b_0).

So χ ≤ ℵ_m in V^𝔸, which is a contradiction. ∎

**Lemma 4.3 (Easton) [standard].** If ℙ is κ-c.c. and ℚ is < κ-closed, then ⊩_ℚ "ℙ is κ-c.c." and ⊩_ℙ "ℚ is
< κ-distributive".

## 5. Theorems B, C and the 𝔻4 placement (L[K] line)

**Theorem B [PROVED modulo [F] 6.2, 6.3, 9.2; (iii) also modulo LIT-ρ].** In W = L[K], let 𝕂 = ∏_{m≥2} 𝕂(G^{(m)}, ω_m)
(full support). In L[K][G_𝕂]:
- (i) GCH holds, with the cardinals and cofinalities of L, and L's □'s;
- (ii) for all m ≥ 2, χ(G^{(m)}) = ℵ_{m+1} and G^{(m)} → EH(ω_m, ω), so f_m = ℵ_{m+1} and (Q-AD_m) hold;
- (iii) G^{(m)} → A(ω_{m+1}, ω_m) ([UPWARD] Cor R^ρ_=).

*Proof.* The profiles: 𝕂_{>n} is < ω_{n+1}-closed, |𝕂_{<n}| ≤ ℵ_n, 𝕂_{≤n} is ω_{n+1}-c.c., 𝕂 is < ω_2-closed,
and |𝕂| = ℵ_{ω+1}.
- (i) Easton (4.3): every ω_n-sequence of ordinals lies in W[G_{≤n}], an ω_{n+1}-c.c. extension.
  - So no regular κ gets cofinality ω_n (n ≥ 2). Cofinalities ≤ ω_1 are excluded by closure, and ≥ ℵ_{ω+1} by the
    ℵ_{ω+2}-c.c.
  - GCH: 2^{ℵ_n} comes from W[G_{≤n}]; 2^{ℵ_ω} = ℵ_ω^{ℵ0} is computed in W; above that, nice names.
- (ii) Fix m, and take 𝔸 = 𝕂_m × 𝕂_{<m} and 𝔹 = 𝕂_{>m}.
  - Theorem A gives χ > ℵ_m in W[G_m].
  - T1 for 𝕂_{<m} (size ℵ_m) gives ⊩_𝔸 χ > ℵ_m.
  - Lemma R gives the same for 𝔸 × 𝔹 = 𝕂.
  - The homomorphism persists.
- (iii) (CI) and □_{ω_m} persist. ∎

**Theorem C [PROVED modulo Theorem B; SKETCH for the relativization of [F] 9.2].** Over V_0 = L[K_1][G_𝕂], force a
fresh K_2 with Q = ∏ Q_i. In V_0[K_2], f_m = ℵ_{m+1} for all m ≥ 2, and SCP_ω holds for K_2.
- Fullness: split Q = Q_{<m} × Q_{≥m} and apply T1 and Lemma R to G^{(m)}_{K_1}.
- SCP_ω [SKETCH]: [F] 9.2 uses of L only GCH, a well-order (for the least choices) and "t ∈ L", which becomes
  t ∈ V_0 because Q adds no ω-sequences.

**5.2 SCP_ω for the same C⃗ after 𝕂: OPEN.**
- For a model M of 9.2, the following are automatic:
  - M-genericity for 𝕂_{<m} ⊆ M and for 𝕂_m (antichains of size ≤ ℵ_m lie in M);
  - master conditions for 𝕂_{>m}.
- Capture of a 𝕂-name Ȧ needs its "equal-θ shadow" in M to be positive. A positivity witness below k may need a
  larger θ, and Lemma 3.2(a) gives compatibility only at equal θ.
- Komjáth's trick works only when the witness comes with the top, as with colourings.
- Rerunning the 9.2 fusion over L fails. 𝕂_j cannot be fused for ω_j stages. Frozen in block j − 1, it leaves the
  capture tasks of that block without answers, since 𝕂_j ⊄ M_ν.

**5.3 𝔻4 placement, now superseded by Cor 1.4.** For the record:
- **Lemma 5.3 [PROVED modulo [U] 4.5's union step].** B(θ) is θ⁺-linked. Colour r by (q_r, EK-index of
  ξ ↦ f^r_ξ) ([ELC] Cor 6.5(a)'s code); like-coloured conditions unite.
- **Prop D [PROVED modulo the profiles].** Fullness present in the ground survives all of 𝔻4:
  - pieces of dense size ≤ ℵ_m use T1;
  - A(ω_m) is ℵ_m-centred and B(ω_{m−1}) is ℵ_m-linked (Lemma 4.1(b));
  - the rest is ω_{m+1}-strategically closed (Lemma R).
- Inserting 𝕂_m for the 𝔻4 graph G(C(ω_{m+1})) would violate (SC1). By Cor 1.4 this is unnecessary.

## 6. Task 1: f_m in L[K]

**Proposition 6.1 [PROVED modulo [F] 6.1–6.2].** Let m ≥ 2.
- (a) Fullness in L implies fullness in L[K]. EH^L is an induced subgraph of EH^{L[K]} on ℵ_{m+1} vertices; apply
  T1 for Q_{<m} and Lemma R for Q_{≥m}.
- (b) Fullness in L[K] ⟺ fullness in L[K_{<m}]. Q_{≥m} adds no ω_m-sequences over L[K_{<m}] (Easton's lemma in its
  strategic form, as Q_{≥m} is only ω_{m+1}-strategically closed; or [F] 6.2's name argument; referee fix 2), so the graph is the same; (⇐)
  is Lemma R.

So non-fullness in L[K] would refute fullness in L, which is a case of [To11] Problem 8.20.
- The ω_m-analogue of the Erdős–Hajnal embedding theorem for size ℵ_{m+1} is an ω_m-chain decomposition ([O2]
  O8.2), i.e. (Q-AD_m). That is what 𝕂_m adds generically, and it is undecided in the ground ([Q]).
- SCP_ω is a sufficient guessing principle for Komjáth's forcing (Theorem A). It gives no ground-model homomorphism.

**Verdict: undecided in L[K].** L[K] has no A(θ). With Cor 1.4 the question is off the critical path for 𝔻4.

## 7. Task 3: [F12]'s two directions, as statements

- **7.1 Fullness ⟺ tag-level chromatic choice [PROVED].** f_m > ℵ_m iff for every V: ω^{ω_m} → P(ω_m) some t*
  has V(t*) ⊆ ⋃{V(s) : s ⊥ t*}.
  - (⇒) is [G] 8.7 on EH.
  - (⇐): for a proper γ, V(t) = {γ(t)} has no such t*.
- **7.2 No confinement on EH [PROVED, ZFC].** For ζ < ω_m, the graph E_ζ = {st : agree(s, t) ⊆ ζ} is ω-coloured by
  t ↦ t(ζ). So chromatic choice never yields an arm whose agreement lies in a set fixed in advance. This is [G]
  8.21D on EH itself.
- **7.3 Fullness ⟹ Row's transfer in the game: HOPE** ([G] (Rich_m), 8.19H).
  - What is new (Cor 2.6): for the particular pair (H_m, z^{(m)}), (M)^club gives the *unconfined* trace-aware
    choice, matching on the actual J_{βθ*}. 7.2 does not forbid this, and 8.21D is bypassed.
  - Whether this closes the game step is [F13] I4, which I have not checked.
- **7.4 Non-fullness at m + 1 ⟹ universal π [PROVED].** p_m(v) = γ(Φ(v)↾P_{m+1}) properly colours every certified
  level-(m+1) graph ([G] 8.2(ii) composed with γ). Here "certified" means the level-(m+1) H-edges x < α satisfying
  the hypothesis of [G] Lemma 8.1(b), |S_{xα}| ≤ ℵ_m (referee fix 3). On them the block count gives bounded agreement
  on P_{m+1}.
- **7.5 Non-fullness ⟹ Opponent wins: HOPE, not established** ([ADG] §7; not duplicated). By Cor 1.4, f_m is full at
  every m in 𝔻4, so this branch is empty there.

## 8. Placement of the results

- Main line (𝔻4): Prop 1.2, Prop 1.3, Cor 1.4, Lemmas 2.1–2.4, Theorem 2.5, Cor 2.6.
- L[K] line: Theorems A, B, C; 5.2 OPEN.
- Both are consistent with [G] 8.21B(e) and [Q] Cor 3.2.

## 9. Sources

- [Ko92] P. Komjáth, *The chromatic number of some uncountable graphs*, Sets, Graphs and Numbers, Colloq. Math. Soc.
  J. Bolyai 60 (1992), 439–444.
  - One web fetch (the scan listed in [LIT]).
  - Text layer via the macOS Spotlight importer; no third-party code.
  - Read: the introduction (definition of G(κ)), Thm 4, Lemmas 1–4.
- No other web access.

## 10. Referee record

**Referee 1** (blind, Claude Opus 5.5, read-only, no web; 1 Jan 2027, about 17:16–17:27). Scope: every PROVED item in §§1–7
(§§2A, 2B were added later). Result: **no GAP, nothing FALSE**.
- HOLDS: Prop 1.2, Prop 1.3, Cor 1.4, Lemmas 2.1–2.4, Lemma 3.2, Theorem A, Lemmas 4.1, 4.2, Theorem B, Lemma 5.3,
  7.1, 7.2.
- HOLDS WITH FIX: Theorem 2.5, Cor 2.6 (fix 1), Prop 6.1 (fix 2), 7.4 (fix 3).

Fixes, all applied:
1. Vertex 0 is isolated in H and J_{0a} = ∅, so (0, a) is a trivial match. The fix builds the H-edge into the
   definition of (M)^club, which then survives.
2. Prop 6.1(b) needs Easton's lemma in its strategic form, or [F] 6.2's name argument.
3. 7.4: "certified" is now defined by the hypothesis of [G] 8.1(b).
4. Labels: Theorem 2.5's claims about L⁻^{𝔻4} also rest on [LIT-CF] and on [G]'s arbitrary-move profile of C(λ).
5. Cosmetic: the vertex in Cor 2.6 is renamed τ. [ELC] 6.2 also covers B(θ), which is λ-strategically closed;
   §1's remark was rewritten.

**Referee 2** (§§2A, 2B; blind Opus 5.5, read-only, no web; 17:26–17:32). Verdict: 2A.1 HOLDS WITH FIX (F1);
2B.1 HOLDS WITH FIX (F2–F6). No GAP. Fixes, all applied:
- F1: the Remark's F must have |F| < θ, not ≤ θ.
- F2: I4's pattern lives on Ω(D_β × ω); map_v is partial.
- F3: "canonical names, fixed by (p, s) with γ_p ≥ v, v ∈ dom s"; V^m(β, p) is defined in W_η via the forcing
  relation.
- F4: the coherent split of a top pair depends on C_α; it is read once C_α is fixed, harmless by 8.21F.
- F5: split points h_v(m − 1), h_v(m) and the ground block coding added to the maps.
- F6: the d^j_ζ colourings are not determined by ⟨C_γ : γ ≤ v⟩ but occur only in row values.
- F7: Φ renamed Ω; GCH and [ELC] 2.5(b) in W^A_θ noted; W_η⁺ added to (c).
The referee confirms the Scope: 2B settles definability of the maps only; I4's covering claim stays open.

**Referee 3** (§2C and item 2‴; blind Opus 5.5, read-only, no web; 17:55–18:04). Verdict: 2C.1, 2C.2, 2C.3,
2C.5 (b) and 2C.6 (a), (b), (d), (e), (f) HOLD. 2C.4, 2C.5 (a) and 2C.6 (c) HOLD WITH FIX. No GAP. Fixes, all applied:
1. The chain stop rule tests S before "upper". The generality remark of 2C.2 adds {β, θ*} ∈ H_m.
2. 2C.3 now states that matches force h_x(m − 1) = χ(m − 1). It also notes the uniform-S alternative, and why I do not
   use it (χ is built in the capture construction).
3. 2C.4: the A^Ē clause gets the Q caveat; (ii) needs χ(m) < h_x(m), since at equality the point is coherent; (i)
   needs h_x(m) < χ(m); new item (v), label-forced points in N_x ∪ [w_ν, x) when |L| ≥ ℵ_m.
4. 2C.5 (a) holds when h_x(m) < β.
5. 2C.6 (c): Δ′ ∪ ψ⁻¹[A^split], the N_x points, and κ_v for Q.
6. 2‴: Cor 2C.3; the self point condition.

**Referee 4** (§2D, the 2D edits in §2C, and item 2⁗; blind Opus 5.5, read-only, no web; 18:13–18:21).
Verdict: 2D.1, 2D.3 (b)–(d) and 2D.4 HOLD. 2D.2 (a), (b), 2D.3 (a) and (e) HOLD WITH FIX. 2D.3 (f) was not
proved, and is relabelled REMARK. No gap in substance. Fixes, all applied:
1. 2D.2 (a) cites 3E.2 (d) and the disjointness of the (IK) intervals.
2. The decoders are block-indexed, so for J¹ the "shrinks" argument holds off Δ, and Δ ⊆ Δ′ is treated wholesale.
   A block-uniform decoder is given as an alternative.
3. Self values carry every copy-clause tag.
4. The equal-height point is also covered via σ(b(ζ), 0) under 2C.5 (b).
5. 2D.3 (e): ψ⁻¹[A^Z] × A^t. ADG 11.2 (b)'s commitment claim is re-argued from 𝒲_b.
6. 2D.3 (f) becomes a REMARK, citing [RE] 3E.8 (κ̂) rather than 3E.5 (b).
7. 2D.4: "shared" is limited to the split nodes, and the case without (IK) is noted.
8. 2D.1: the liveness home is (LIVE^ex_f) for the final κ. The stale "not checked" line in 2C is deleted.

**Referee 5** (§2E and item 2⁵; blind Opus 5.5, read-only, no web; 18:51–19:00). Verdict:
- HOLD: 2E.1 (a), (b); Def 2E.2 with 2E.2A; 2E.2B; Thm 2E.2C; 2E.4 (a) as an implication.
- HOLD WITH FIX: 2E.3 (a), (b).
- FALSE: 2E.1 (c).
- Refuted as stated: (Old-τ).
- Overclaims in 2E.6 and the Conclusion.

Fixes, all applied:
1. 2E.1 (c) was "incoherent for all but ℵ_m later arms". It is replaced by the exact dichotomy: p is non-critical for
   x_μ when ρ̄(w_μ, x_μ) < ρ̄(p, α), and in S_μ(x_μ) otherwise. So arm choice is a finer cone. 2E.6 (iii) and 2⁵
   are rewritten to match.
2. 2E.2C adds the recursive decoder Φ^♯ → Φ^{κτ}, so A^♯ ⊆ A^{κτ}, as 3E.11C–D need.
3. 2E.3 (a) now yields (Res^♯) and (Clean^♯) for Φ^♯. 2E.3 (b) uses limit μ only (3C.2 (d)), states CH for the
   count, and states that the arms carry the top's label.
4. (Old-τ) at all old points is refuted by [ADG] 11.3's k′, which folds τ′_v(0) and τ_v(j, 0). It is restricted to
   the critical points of S_ν(x), with 0 forbidden only at critical points. A fixed fold at a critical point is
   still a threat, which needs 2E.5. The status is OPEN.
5. 2E.6 (i): 3E.5′ covers every map into ω_{m+1}. (ii): 3E.8I (b) compares reads with pattern capacity, and 3E.6 (c)
   shows only that Σ cannot contain all transitions.
6. The Conclusion now says "no Row-side proof is known", not "not provable". It also notes that 11.5′'s moving
   points at positions < ω_{m+1} are now harmless.
7. 2E.1 (b) notes the transfer of [O3] F2 to [FR] §5.4's fusion, which is not re-checked. The Setting notes that
   arms of level m + 1 lie at stages below ω_{m+1}. 2E.5 notes that its addresses read k(v).

**Referee 6** (§2F and item 2⁶; blind Opus 5.5, read-only, no web; 19:20–19:33). Nothing is FALSE. Verdicts:
- 2F.1 (a)–(d) and 2F.2: CORRECT.
- "Which rows", Lemma 2F.3 and 2F.3′ (a): CORRECT WITH FIX.
- The converse of 2F.3, and 2F.3′ (b)–(d): CORRECT. (d) is stronger than stated.
- 2F.3″: the inversion and counts are CORRECT. The x/α clause was a GAP.

Fixes applied:
1. 2F.1's [T] 10.6 bullet now reads x⁺ ≤ θ. At θ = x⁺, ℙ_x has dense size ≤ x^x = θ ([T] 10.1 (b)), so the λ-c.c. holds.
   2F.0 now lists (M3), the ground ω-colourings c^{(m)}_ζ, which port as (H2) of [T] 3.2.
2. "Which rows": F^{m−1} := 0 is justified by what 8.24B (ii) and 3E.8B (ii) read (σ^m only), not by stripping.
3. 2F.3: the arithmetic needs only that ℵ_m = ℵ_{m−1}⁺ is regular. m ≥ 2 is a design requirement. (Under CH,
   ω_1^{ℵ_0} = ℵ_1, so the earlier "m ≥ 2 is used for ω_1^{ℵ_{m−1}} = ℵ_m" was wrong.)
4. 2F.3′ (a) needs a limit-block rule that lowers the block; chains then stay finite. 2F.3′ (d) is now unconditional
   for rows with a block at every j < η: node 0 is read at position 0 of every block and jumps to κ̂_0(0) ∈ P_1 ⊆ Z
   ([RE] 3E.8F), so the fold has η entries.
5. 2F.3″: the x/α clause is now conditional on an analogue of [RE] 3E.8D (c) for the injective design. (S0) is
   flagged as a real requirement at fixed points, since [COF]'s indexing violates it.
6. "Which designs": the non-injective map is the position map ζ ↦ κ̂_i(ξ^v_ζ); the node map is injective ([G] 8.25G
   (d)). N2 is defined only at blocks k + 2; blocks λ + 1 go with the limit-block HOPE.
7. 2F.5: 2D.3 (c) is PROVED only relative to 2C.2 at η. "The ported rows" was undefined and has been removed.
8. §0 2⁶, the 2F.4 table and the Note now carry (S0), the 3E.8D (c) analogue and the limit-block rule.

**Referee 7** (§2G and item 2⁷; blind Opus 5.5, read-only, no web; about 20:07–20:18, per the agent run time). Nothing is FALSE.
- *Verdicts.*
  - HOLDS: 2G.1 and 2G.7 (the latter = PORT P.10).
  - HOLDS WITH FIX: 2G.2, 2G.3, 2G.4, 2G.5 and 2G.6.
  - One GAP, in 2G.5 as first written: P.11 (a) assumes that routes avoid D_bad.
  - Item 2⁷ was overstated in three places.
- *Fixes, all applied by 20:18:*
1. 2G.4 (b), (c) and 2G.2: the address set 𝒜 contained P_m, of size ℵ_{m+1}. It is replaced by the Z-type set
   𝒜_Z = (P_base ∪ P_{≤m−1} ∪ N_m) × words × labels, of size ℵ_m, and E-addresses are indexed relative to their
   pull-back (PORT Q.5).
2. The x/α clause of 2G.4 (d) now excludes dead endpoints.
3. The converse of 2G.2: the overflowing slot is the fold, P_v(s), P_v(t) or P_v(s, t), according to the types of
   c_0's address and of q.
4. 2G.3: its rows have a full block at every index. It is stated with |J ∖ (m+1)| ≥ ℵ_m, not |δ| ≥ ℵ_m, because
   FREE's J = [j_0, δ) can be small: δ = ω_2 + ω, j_0 = ω_2 + 1.
   - On FREE's rows, (H) fails below j_0, and the relevant failure is that of (S0) at m ≤ j_0.
   - "Exactly at m ≤ γ" is dropped.
   - The live c_0 and (H) are added where they are used, including in 2F.3″'s pointer.
5. 2G.5:
   - inversion is cited from P.7′ and [COF] 5.1 (iii), not from P.4;
   - the self point is excluded from the stop rule;
   - Q.3's X entry on the D_bad copy values, and P.7 (b), are added to the label;
   - the c-part chains through ψ(c) and κ̂_{b(ζ)}(c) go through the stop rule, and the residue is Q.7's pair residue.

   This closes the GAP. The coordinator's note from p1175port (PORT §Q) was received at about the same time, and
   2G.5 is aligned with Q.3–Q.9.
6. 2G.6:
   - the alphabet bound is |Λ_m| ≤ θ·ℵ_{m−1} + ℵ_0 = ℵ_{m−1};
   - (L2) is added as a hypothesis;
   - the reserved-piece side condition is a precaution only, and the empty alternative is dropped;
   - "settles the count half of 3G.7" becomes "settles 8.24F's slot count". README 7.17's agreement count for the
     modified full blocks is still unchecked, and κ̂-jumps are not injective, so they are slot-count-safe only.
7. 2G.7: "no route stop above m", with T_i ∩ [m, i) ≠ ∅.
8. Item 2⁷ and 2G.8 are toned down on the three points.

**Referee 8** (§2H and item 2⁸; blind Opus 5.5, read-only, no web; about 20:28–20:37, per the agent run time).
Nothing is FALSE.
- *Verdicts.*
  - HOLDS: 2H.3 (a), (b); 2H.6 (a) (given fix 2) and 2H.6 (b).
  - HOLDS WITH FIX: 2H.1, 2H.2, 2H.3 (c), 2H.4, 2H.5, 2H.6 (c).
  - SKETCH, honestly labelled: 2H.6 (d).
  - Item 2⁸ was overstated in three places.
- *Fixes, all applied by 20:37:*
1. The reserved pieces Q_{z,n} are justified by Lemma 6.8's (D1) allocation, as in 3G.7.
2. All copy values use a uniform code 2·⟨a, r⟩ + 1, padded with zeros, and p is defined by recursion. This makes
   2H.2's A^{T3} ⊆ A legitimate.
3. 2H.3 (c) is labelled modulo (IK) and 3G.4's first clause. The self point is separated by parity.
4. 2H.4: the mixed-level term is Inc_ρ, of the same size as the old ρ̄-term, which it replaces at (T2) blocks.
   U′(l) ≥ s_0 ≥ θ is stated.
5. 2H.5 is rewritten. Non-injective reads never break 7.17 where 7.17 holds: (a) needs (D3), and (b) needs
   |Z| ≤ ℵ_m, both already needed for the old Inc term. The large-agreement example is marked conditional, and the
   bullet at non-fixed η is SKETCH.
6. The relay says "same form as O2". A capture with w_ν <_{m−1} x is needed separately at hybrid fixed points.
7. 2H.6 (d) aims at R^{fc} ∪ R^{nd}_{Z,pair}, and the closing argument is added. It is still SKETCH.
8. New Proposition 2H.7, the recommended design: (T1) at the cf-ω full blocks and X at the cf > ω full blocks, with
   an injective closure.
9. Item 2⁸: the modulo list is restored, X is moved under stripping, and the κ̂ criterion is corrected.
10. Stale "7.17 unchecked" text in item 2⁷, 2G.6 and 2G.8 now points to §2H.
