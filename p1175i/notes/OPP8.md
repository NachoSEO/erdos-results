# OPP8: phase 8, adversary of REPLY's κ̂-rows (3E.8, 3E.10), and GUESS 8.9 (c) for the (M)-π-rows (1 Jan 2027, from 18:10 CET)

*Brief (coordinator, about 18:10).*
- (1) Be the adversary of REPLY §3E.8 and §3E.10, independently of REPLY's referee D. Do the three tags reduce
  (Clean^{joint}) to (Clean^{κ,joint})? Look for a reply reading the tags, a count above ℵ_m, or a critical point
  that is not private in the <_m-cone.
- (2) Check GUESS 8.9 (c) for the (M)-π-rows.
- Not in scope: §8.25's final row family and (Cap_{<m}).

*Sources.*
- [R] = REPLY.md, 3E.8A–3E.8H and 3E.10A–C, as of 18:17, with referee D's edits in place.
- [G] = GUESS.md: 8.9, 8.17B, 8.24, and 8.25.1–8.25.3.
- [FR] = ../../p1175h/notes/FREE.md: Setting F.0, F.3, §§5.3–5.5.
- [O7] = OPP7.md.

Web fetches: 0 of 5. No code was run.

*Labels.* PROVED items are self-checked and refereed (§R). SKETCH and HOPE are as usual.

## 0. Verdicts

| Item | Verdict |
|---|---|
| 3E.8B (nothing is lost; E-tags give A^κ ∩ P_{m+1} ⊆ b⁻¹[J], A^κ ∩ P_m ⊆ slice⁻¹[J]) | HOLDS |
| 3E.8C/D (addr*, coherence up to critical points) | HOLDS |
| 3E.8E (8.24G, 8.24H and 8.24H* with Φ^κ and Clean^κ; the counts) | HOLDS |
| 3E.8G (a) (no critical point below w_ν in the <_m-cone, so critical points are private) | HOLDS |
| 3E.8H (the reduction (Clean^{joint}) → (Clean^{κ,joint})) | HOLDS |
| 3E.10B (immunity to J5) | HOLDS WITH FIX (round 14): "never makes Clean^κ fail" should read "never forces it to fail". Its uncovered coding case is 8.1 (b) |
| GUESS 8.9 (c) for the (M)-π-rows (via 8.24C and 8.25B) | HOLDS, at every m ∈ J* = [2, ω) with m ≥ n_0 |

**No escape found.**
- *Replies reading the tags.* These are absorbed. Addresses and slots are built from maps (ρ, ρ̄, ht, lev, κ̂, ψ),
  never from row values. So the fold and P_v are reply-indifferent, whatever u reads.
- *Labels reading the tags.* These are absorbed as well, because (Clean^{joint}) quantifies over all type names.
- *Counts.* None exceeds ℵ_m.
- *Private in the <_m-cone.* Every critical point is private there.

**New: Proposition 8.1.** The whole of Clean^κ sits on ≤ ℵ_m absolute coordinates of the single block P_{m+2}.
So the top-side kill (PROVED in general in REPLY 3E.11D) should need only one anti-tag, in block m + 2. That
reduction is SKETCH (8.1, Consequence (ii)).

## 1. The checks (part 1)

**3E.8A.**
- Φ^κ is well founded: κ̂_i(ξ) ∈ P_{i+1} with i + 1 ≤ j − 1.
- The T-tag is present exactly when i ≤ j − 2. So a level-(m + 1) node carries a T-tag in every block j ≥ m + 3,
  and none in block m + 2. This is used in 8.1.
- For i = 0, κ̂_0(ξ) ∈ P_1, where R_1 ≡ 0. So T = 0 for level-0 nodes. This costs nothing, since P_1 ⊆ Z(v) for
  m ≥ 2.

**3E.8B (ii).**
- In block m + 1, the copy positions carry ⟨F^m, σ^{m+1}⟩. Equal copy values force equal F^m, and [O7] 7.4's
  three-case argument then gives ζ < β′ and b_m(ζ) ∈ J, with no height condition.
- In block m, σ^m gives (0, ζ) ∈ J.
- F^1 = 0 (the 8.25 correction) affects only block 2's F-component, and 3E.8B (ii) at m = 2 uses only σ^2.

**3E.8D.**
- (a) For ζ in a block j ≥ m + 2, x <_{j−1} α, so the ζ-th node is common. At ζ = s_x the node is x itself, and
  lev(x, x) = 0 ≠ m + 1 = lev(x, α). The level tag separates there. Nit (round 14): a jump at ξ = v (level 0)
  inverts in pred_0(v) ∪ {v}, not in pred_0(v).
- (b) (2.5) for ρ̄ gives ρ̄(ξ, x) ≤ ρ̄(x, α) < ω_{m+1} at every incoherent node.
- (c) The induction is sound.
  - A jump ends the chain at κ̂_i(ξ), which is intrinsic and lies in A^κ by the T-tag.
  - A standard step at a non-critical node keeps a common position in A^κ.
  - Positions in a block ≥ m + 2 that lie in A^κ are below both heights, by (a).
  - The first-coordinate part uses the fourth component Φ^κ(·)(κ̂_i(c)) for i ≤ m, and coherence for i ≥ m + 1.

**3E.8E (counts).**
- Z-type addresses come from Z(v) (≤ ℵ_{m−1} endpoints), with countably many finite records.
- Jump inversion: ξ is the element of pred_i(v) at height ht_i(ξ), and ζ = ht_{j−1}(ξ).
- First coordinates of level ≤ m − 1 land in Z, since κ̂_i(c) = ht_i(c) < h_v(i). Those of level m land at
  ht_m(c) ∈ P_{m+1} (E-type), one per pull-back.
- Per t there are ≤ 2 endpoints and countably many records.
- So fold_m has ℵ_m values, P_v(t) has ℵ_m, and P_v(s, t) has ℵ1. Every row value is in ω.
- The tags are values and never maps, so (M4) holds.
- The windows only shrink, so the inclusion J^κ ⊆ J ⊆ W of 8.9 (a) still holds.

**3E.8G (a).** This is checked with ρ̄, using (2.4) for ρ̄ and ρ̄(·, α) = ρ̄(·, w_ν) below w_ν.
- Since w_ν ⊴ α, ρ(·, α) = ρ(·, w_ν) on w_ν, and ρ̄ is computed from ρ(·, v)↾(ξ + 1).
- Let ξ < w_ν be an incoherent node. Then ρ̄(ξ, α) ≤ ρ̄(w_ν, x) < ω_m, so lev(ξ, α) ≤ m.
- Let c < w_ν be an incoherent first coordinate. Then ρ(c, α) ≤ ρ(w_ν, x) < ω_m.
- The nodes read by x's chains lie in pred(x) ∪ {x}, and x itself has level 0 for x. So Crit ⊆ [w_ν, x).
- The intervals [w_ν, x_ν] of distinct stages are disjoint, because x_ν < w_{ν+1}. ht_{m+1} is injective on
  pred_{m+1}(α). So the corresponding coordinates are disjoint as well.

**Tags and the type quantifier.**
- The Opponent's labelling enters (Clean^{joint}) only as a type name τ̇, and τ̇ ranges over all names. So no label
  rule, tag-reading or not, is outside the hypothesis.
- Suppose the critical points are killed from the top's side (3E.8G's private kill, with the top's anti-tags
  chosen last). Then the kill can treat **every** arm's private set at once, since they are disjoint. The type of
  the top is decided afterwards, by r′ ≤ r, and it constrains only its own value. So a type name reading the top's
  anti-tags cannot block the kill.
- This paragraph is superseded by REPLY 3E.11B (c), which proves the legality of the kill (round 14).

## 2. Proposition 8.1 (Clean^κ lives on block m + 2)

**Proposition 8.1 [PROVED from 3E.8A, 3E.8D (a), (b) and its induction, LIT-ρ (a), (2.4), (2.5), [E] 8.2 and [F] 4.1 (ii);
refereed round 14, HOLDS WITH FIXES, applied].** Let (x, α) ∈ T^M have
level m + 1 with m ≥ 2. Write:
- Crit⁰ for the set of critical nodes (lev(ξ, x) = lev(ξ, α) = m + 1 and ρ̄(ξ, x) ≠ ρ̄(ξ, α));
- Crit¹ for the set of critical first coordinates (lev = m + 1 for both, ψ_x(c) ≠ ψ_α(c));
- K_{xα} := κ̂_{m+1}[Crit⁰ ∪ Crit¹] = {ht_{m+1}(ξ) : ξ ∈ Crit⁰ ∪ Crit¹} ⊆ P_{m+2}.

Then:
- (a) (C1^κ) holds iff A^κ ∩ κ̂_{m+1}[Crit⁰] = ∅.
- (b) If A^κ ∩ κ̂_{m+1}[Crit¹] = ∅, then no critical c lies in J¹(J^κ_{xα}).
- (c) (C1^κ) together with the first clause of (C2^κ) implies the second clause of (C2^κ) (chains of ψ_x(c), c ∈ J¹ of
  level ≥ m + 1). Round-14 fix: for a critical c ∈ J¹, ψ_x(c) need not lie in A^κ.
- (d) Hence: if Φ^κ(x)(ζ) ≠ Φ^κ(α)(ζ) for every ζ ∈ K_{xα}, then Clean^κ(x, α). Also |K_{xα}| ≤ ℵ_m, and every
  ζ ∈ K_{xα} is a copy position of block m + 2 for both vertices, at which both read the same node ξ.
- (e) Under 3E.8G (a)'s hypotheses (w_ν ⊴ α and w_ν <_m x_ν), K_{x_ν α} ⊆ κ̂_{m+1}[[w_ν, x_ν) ∩ pred_{m+1}(α)]. The sets
  K_{x_ν α} are pairwise disjoint over the stages ν (round-14 fix: disjointness is claimed for these sets only).

*Proof.*
- *Reading positions.* Let ξ ∈ pred_{m+1}(x) ∩ pred_{m+1}(α). Then ζ := ht_{m+1}(ξ) < min(h_x(m+1), h_α(m+1)), and in
  block m + 2 both vertices read ξ^v_ζ = ξ there, since pred_{m+1}(ξ) = pred_{m+1}(v) ∩ ξ ([F] 4.1 (ii)). Every
  critical node and every critical first coordinate lies in pred_{m+1}(x) ∩ pred_{m+1}(α), since ρ < ω_{m+1} for
  both.
- (a) "⇐".
  - Suppose (C1^κ) fails. Take ζ ∈ A^κ in a block ≥ m + 2 whose x-chain reads a critical node, and take the first
    such read, at position ζ_k in block j.
  - Before ζ_k, the chain reads only nodes of level ≥ m + 2 (coherent by 3E.8D (b)) or non-critical nodes of
    level m + 1; a node of level ≤ m would have ended the chain by a jump. So 3E.8D (c)'s induction, which needs
    Clean^κ only at critical reads, shows that ζ_k is common to both chains and lies in A^κ.
  - If j ≥ m + 3, the node ξ has level m + 1 ≤ j − 2, so the T-tags are present. Agreement at ζ_k gives
    Φ^κ(x)(κ̂_{m+1} ξ) = Φ^κ(α)(κ̂_{m+1} ξ), that is, κ̂_{m+1}(ξ) ∈ A^κ.
  - If j = m + 2, then ζ_k = ht_{m+1}(ξ) = κ̂_{m+1}(ξ) itself.
- (a) "⇒".
  - Suppose ζ = κ̂_{m+1}(ξ) ∈ A^κ with ξ ∈ Crit⁰. ζ lies in block m + 2 and reads ξ. The level is m + 1 ≥ m + 1, so
    the first step is a standard step, at a critical node. So (C1^κ) fails.
- (b) c ∈ J¹(J^κ) forces equal F^κ. The fourth component then gives Φ^κ(x)(κ̂_{m+1} c) = Φ^κ(α)(κ̂_{m+1} c) when
  lev(c, ·) = m + 1.
- (c)
  - Let c ∈ J¹ have level ≥ m + 1 and not be critical. Then ψ_x(c) = ψ_α(c). This holds by 3E.8D (b) for level
    ≥ m + 2; at level m + 1 it is what "not critical" means.
  - The second component of F^κ puts ψ(c) in A^κ.
  - If ψ(c) lies in a block ≥ m + 2, then (C1^κ) applies to it. Otherwise there is no chain.
- (d)
  - (a) and (b) give Clean^κ's first clause and (C1^κ), and (c) gives the rest.
  - Count: every critical node lies in Inc = {ξ < x : ρ̄(ξ, x) ≤ ρ̄(x, α)}, by (2.5), and |Inc| ≤ |ρ̄(x, α)| + ℵ0
    ≤ ℵ_m (LIT-ρ (a) for ρ̄). Every critical first coordinate lies in Δ′ = {c < x : ρ(c, x) ≤ ρ(x, α)}, which has
    size ≤ ℵ_m.
  - Reading positions was shown first.
- (e) This is 3E.8G (a), together with the injectivity of ht_{m+1} on pred_{m+1}(α). ∎

*Consequences.*
- (i) (Clean^{κ,joint}) follows from a block-(m + 2) statement: for every live adjacent task (the reduction uses only
  the selected one), some arm x has
  Φ^κ(x) ≠ Φ^κ(α) on K_{xα}, a set of ≤ ℵ_m copy positions of P_{m+2}. [PROVED, by 8.1 (d).]
- (ii) [SKETCH, round-14 label fix] With an anti-tag τ_v(m + 2, ζ) in block m + 2's copy clause only, the top's late choice τ_α(m + 2, ζ) ≠
  τ_{x_ν}(m + 2, ζ) on K_{x_ν α} kills every arm in the <_m-cone simultaneously.
  - There is one value to avoid per coordinate, by 8.1 (e).
  - Killing coherent agreement of later arms at these coordinates is harmless, because windows only shrink.
  - REPLY 3E.11B–D (written while this file was drafted) PROVES the general kill, with τ in every block and τ′ on
    first coordinates. By 8.1 it should reduce to this single block-(m + 2) anti-tag:
    - keep 5-tuples, with τ = 0 outside block m + 2, so that no block-indexed decoder is needed;
    - drop τ′, since 8.1 (b) already puts critical first coordinates onto K;
    - re-prove 8.1 for Φ^{κτ}, with the T-tags and F's fourth component reading Φ^{κτ}.
    The re-proof is not written, which is why (ii) is SKETCH.
- (iii) So, modulo that SKETCH, (Clean^{κ,joint}) reduces to capture in the <_m-cone, i.e. (Cap_{<m}), as REPLY
  says. The kill itself needs no F4 outside block m + 2, and no (Sp).
- (iv) Outside the <_m-cone (3E.8G (b)), K_{xα} ⊆ κ̂_{m+1}[S_ν ∪ [w_ν, x)] (round-14 fix). The private part remains,
  and the shared part is κ̂_{m+1} of REPLY's set S_ν. This is the
  same ≤ ℵ_m set for every arm at stage ν with the same ρ̄(w_ν, x). So the residue to be avoided is the rows'
  disagreement at ≤ ℵ_m fixed block-(m + 2) coordinates. Whether this is easier than REPLY's cross-read formulation
  is a HOPE.

## 3. GUESS 8.9 (c) for the (M)-π-rows

**Verdict: HOLDS [checked against [FR] §§5.3–5.5, [G] 8.24C, 8.25B (E), (L), 8.25C; modulo [FR] F.4's inputs and
(M1)–(M4)].** In W_η, for the (M)-π-rows and targets T^M, the following holds for every labelling c, with α as in
[FR] F.4 (a) and κ = c(α). For every m ∈ J* = [2, ω) with m ≥ n_0(κ), there are ℵ_{m+1} arms x ∈ T^M_α with:
- lev(x, α) = m + 1 and c(x) = κ;
- one common π_m(x) = β_m ∈ C_m ∩ N_{H_m}(θ*_m);
- |J_{xα}| ≤ ℵ_m.

*Check.* [FR] §§3–5 use the free-value graph G^{(m)} at exactly the places listed in 8.24C. I checked every
occurrence.
- l. 116: c^{(m)}_ζ. This is replaced by (M3).
- l. 118: the definition of E^m. This is replaced by 8.24A's E-data (round 14).
- l. 302: F.4 (a)'s adjacency condition. It now reads H_m (round 14).
- l. 194–195 and l. 462: the windows. These are replaced by 8.24B (iii).
- l. 377–379: the chromatic choice. This is replaced in one of two ways:
  - F.3 (a) on H_m↾C_m, whose χ > ℵ_m is (Club-χ)(H_m) in (M2); or
  - (M2)'s set-valued choice on C_m ([O7] Lemma 7.2), which is 8.25B (E).
- l. 385, 409, 452: N(θ*). These use only the neighbourhood. For T^M, β must be in C_m, which holds because the
  choice is made on H_m↾C_m.
- l. 266: F.3 (b)'s list of absolute objects. The (M)-objects z, b_m, C_m, H_m and c^m lie in the ground W_η, and
  P × R adds no sequences of length ≤ η. So they are unchanged in W_η[G_P × G_R].

The vertex graph H = H^{(J,δ)} (l. 111) and its colourings d^i_ζ still use the LHR graphs G^{(i)} **on heights**.
These are untouched, and (G1) for them is LIT-LHR. Notation warning: 8.24's "H_m" (the Q(ℵ_m) graph on ω_{m+1}) and
[F]'s "H_{j−1}" (vertex-graph edges with ρ < ω_{j−1}) are different objects. 8.24E uses the latter correctly.

*Two points to record.*
- (a) m = 1 is excluded throughout ([FR] R gives π_m only for m ∈ J*). This matches [O6] 6.10: at star level 1 the
  π-reading reply on P_1 ⊆ A kills every certified pair.
- (b) In version (E), the choice gives β < θ*_m. F.3 (a) alone may give β > θ*_m, which is harmless for 8.24B
  (min/max), and 8.25B uses (E) or (L) anyway.

## §R. Referee

*Round 14* (agent a4b8d7fb9582b0387, blind, read-only, no web). It read the current REPLY, including 3E.11.
- REPLY 3E.8B, 3E.8D, 3E.8E, 3E.8G (a) and 3E.8H: HOLD. The referee found no escape either:
  - addresses and slots ignore both the reply and the type name;
  - the counts are ℵ_m, ℵ_m and ℵ1;
  - Crit ⊆ pred_{m+1}(α) ∩ [w_ν, x) in the <_m-cone.
- 3E.10B: HOLDS WITH FIX (wording: "never forces it to fail").
- Prop 8.1: HOLDS WITH FIXES, all applied.
  - (a), (b) and (d) are correct.
  - (c) restated: it needs (C2^κ)'s first clause.
  - (e): disjointness holds for the sets K.
  - Citations added.
  - Consequence (i): PROVED.
  - Consequence (ii): now SKETCH at its head, given REPLY 3E.11B–D.
  - Consequence (iv): K ⊆ κ̂[S_ν ∪ [w_ν, x)].
- §3, 8.9 (c) for the (M)-π-rows: HOLDS. Two places were added (l. 118, l. 302), and the vertex graph is untouched.
