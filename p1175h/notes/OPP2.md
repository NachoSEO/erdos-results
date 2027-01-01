# OPP2.md: phase 2, the Opponent side of the sparse label game 𝔖

Started 1 Jan 2027, 12:32 CET. Text only, no code run, no web used. Labels: **PROVED** (complete argument here,
self-checked; blind referee verdict in §O9), **SKETCH**, **HOPE**. Notation as in OPP.md (η = ℵ_ω, λ = η⁺, GCH,
D_a = a × η, J_ba = agree(z_b, z_a) ∩ D_b, dangerous = |J_ba| < η, D_1 = {0} × η ≅ η), LABEL.md (H, G^{(i)},
h_v(i) = ht_i(v), SCP_ω, M′^{(j)}, B_n, I_n, U*_n) and p1175e (N_η, A(μ, ν), realisation rows, Lemma 8.1, Lemma 8.2).
- **LIT-ρ** (p1175e Lemma 8.2): for α < β < γ < λ, (a) |{α < β : ρ(α, β) ≤ ν}| ≤ |ν| + ℵ0; (b) ρ(α, γ) ≤
  max(ρ(α, β), ρ(β, γ)); (c) ρ(α, β) ≤ max(ρ(α, γ), ρ(β, γ)).
- **lev(u, v)** = the least i ≥ 1 with ρ(u, v) < ω_i.
- **𝔖^{υ,T}**: the sparse label game of Corollary M.1 with targets: Row wins if at some step a, for some n, more than
  ℵ_n *targeted* pairs (b, a) ∈ R have k_b = k_a and |J_ba| ≤ ℵ_n, or a targeted same-label pair of R has an empty
  window. 𝔖^{0,T} is the case υ ≡ 0, where R is the set of all dangerous pairs.
- Against a fixed sequence of rows, an online labelling is just a function k: λ → η, and "sparse" is a property of k.

Items are numbered O1–O7 to avoid clashes with p1175e's Lemmas 8.1–8.4.

## O0. Answers to the three questions

**(1) Sparse labellings in L[K] and L[K][G_P] against the strongest rows.**
- No *symmetric* sparse colouring exists in either model (Lemma O1, PROVED): symmetric sparseness is equivalent to
  χ(N_η) ≤ η, and Theorem D gives χ(N_η) = λ. So a sparse labelling must genuinely use the order of play.
- **None exists against sub-level rows** (Theorem O5, PROVED relative to LABEL 4.4). Suppose that, for infinitely many
  levels i, every H-edge of level i has window ≤ ℵ_{i−1}. Then in L[K][G_P] no labelling is sparse on the
  H-targeted pairs, so Row wins 𝔖^{0,T}. The proof is LABEL's fusion, with each colour task recurring ℵ_{m+1}
  times in block m.
- Rows of this kind exist if (AD^G_i) holds for infinitely many i (Proposition O6, PROVED relative to the proof of
  Theorem B). (AD^G_i) says that G^{(i)} maps into A(ω_i, ω_i).
  - Equivalently (Lemma O8.2), G^{(i)} is the union of an increasing ω_i-chain of countably chromatic spanning
    subgraphs.
  - χ(G^{(i)}) = ℵ_{i+1} (Proposition O8.4), so no map into A(ω_i, ν) with ν < ω_i exists. (Q-AD) is exactly the
    boundary case.
  - The same statement one level up, an ω_{i+1}-chain of initial segments, is free (Remark O8.1), and H′ rows use
    it. So the compression from ω_{i+1} to ω_i is the precise "one cardinal short".
- **FABLE9's Conjecture (Opp) fails for such rows** (Corollary O5′). So (Opp) can hold in L[K][G_P] only if
  (AD^{G^{(i)}}) fails for all but finitely many i, and more generally only if no (SL_I) rows exist there.
- **Every infinite set of levels carries χ(H) > η, and no finite set does** (Corollary O5″). An Opponent must
  therefore handle a whole tail of levels at once.
- **The AD form of I5 is dead**, but its graph form is not. For ℓ ≥ 2, every family of functions ω_ℓ → ω with
  pairwise agreement < ℵ_ℓ is countable (Lemma O7, PROVED). So the pairwise-small-agreement families that FABLE9's
  I5 asks for exist only on blocks indexed by ω_1, where a Kurepa family exists in L. They are impossible on every
  block of size ≥ ℵ_2. Only (AD^G) survives, and no obstruction to it is known.
- **Against Theorem-B rows and level-jump rows: undecided.** I found no sparse labelling and no refutation. The
  balance law (Theorem O4) says exactly what a refutation needs: ℵ_{k+1} sub-level windows at one vertex.
- **I3** is a capture device only. By O4(c) it helps only together with something that lowers windows (I2, I5 or
  (AD^G)). FABLE9 says the same.

**(2) The weakest hypothesis, and the models it rules out.**
- The weakest sufficient hypothesis I can prove is **(SpK)**, a static ◁-sparse colouring of ω^η. Lemma O2 (PROVED)
  gives (SpK) ⇒ (S) ⇒ Opponent wins 𝔊_η, 𝔊^T_η and 𝔊^{T,W}_η with a static strategy.
- The chain of implications is
  (K) ⇒ χ(N_η) ≤ η ⟺ symmetric sparse ⇒ (SpK) ⇒ (S) ⇒ Opponent wins 𝔊^{T,W}_η.
  Every converse is open except the second, which is an equivalence.
- **Models ruled out for the cofinality-ω route**: at least the GCH models of (S) at ℵ_ω (the converse is open).
  These include every model of χ(N_η) ≤ η and every model of χ(N^C) ≤ η for one C (FABLE9).
- **No GCH model of χ(N_{ℵ_ω}) ≤ ℵ_ω, or of (S) at ℵ_ω, is known** (referee correction). p1175e Prop 8.4 (an
  ω1-strongly compact κ ≤ η) is vacuous at η = ℵ_ω: pushing a fine ω1-complete ultrafilter on P_κ(ℵ_{ω+1}) forward by
  x ↦ sup x gives a uniform countably complete ultrafilter on ℵ_{ω+1}, whose completeness would be a measurable
  cardinal ≤ ℵ_{ω+1}.
- No model of □_{ℵ_ω} is known to lie in this class either. L itself is undecided, since (K) and χ(N_η) ≤ η are open
  there. In L[K] and L[K][G_P] the symmetric form fails (O1), and (SpK) and (S) are open.

**(3) The balance law** is Theorem O4 (PROVED, elementary):
- for every a and k, at most ℵ_k predecessors b of a have lev(b, a) ≤ k;
- so windows ≥ ℵ_lev on the targeted pairs make every labelling sparse;
- and every violation of sparseness at a vertex consists, up to ℵ_k exceptions, of **sub-level** pairs (window
  ≤ ℵ_k < ℵ_lev).

The law is **sharp**: Theorem O5 shows that sub-level windows on all H-edges of infinitely many levels suffice for
Row in 𝔖^{0,T}. Theorem-B rows sit exactly on the threshold, since their bound is |J| ≤ ℵ_lev.

**Caveat.** O5 refutes only the υ ≡ 0 sparse Opponent. By Corollary M.1, Row must win 𝔖^υ for *every* first reply
υ. So O5 does not give Row a win in 𝔊. To beat 𝔖^υ the captures must also be υ-unseparated on windows of size ℵ_m,
and there are ℵ_1^{ℵ_m} = ℵ_{m+1} patterns: one cardinal too many for a block-m colour task (SKETCH; this is REPLY
Obs 3.6 again).

## O1. Symmetric sparseness

**Lemma O1 [PROVED].** (ZFC.) Call k: ω^η → η *symmetrically sparse* if (i) k(f) = k(g) and f ≠ g imply
agree(f, g) ≠ ∅, and (ii) for every f and n, |{g ≠ f : k(g) = k(f), |agree(f, g)| ≤ ℵ_n}| ≤ ℵ_n. Then a
symmetrically sparse k exists iff χ(N_η) ≤ η. The same holds for the restriction to any F ⊆ ω^η, with N_η↾F.

*Proof.*
- (⇐) Let c be a proper colouring of N_η with η colours. If f ≠ g have the same colour, they are not N_η-adjacent,
  so |agree(f, g)| ≥ η. Then (i) holds and the sets in (ii) are empty.
- (⇒) Fix a class K_κ = k⁻¹(κ). An N_η-neighbour g of f in K_κ has |agree(f, g)| ≤ ℵ_n for some n. By (ii), f has
  at most Σ_n ℵ_n = η such neighbours. So every vertex of N_η↾K_κ has degree ≤ η.
- A connected component of a graph with all degrees ≤ η is the union of its distance spheres around one vertex.
  There are countably many spheres and each has size ≤ η, so the component has size ≤ η.
- Colour each component of N_η↾K_κ injectively into η, and colour f ∈ K_κ by (κ, its colour in its component), using
  η × η ≅ η. An N_η-edge inside K_κ lies inside one component, so its ends get different second coordinates. An edge
  between classes differs in κ. So χ(N_η) ≤ η. ∎

- *Consequence.* In L[K] and in L[K][G_P], χ(N_η) = λ (Theorem D; LABEL §5), so no symmetrically sparse colouring
  exists. A sparse labelling of the game must use the order of play.
- *Remark.* Any well-order of type λ gives every vertex ≤ η predecessors, so "≤ η same-label dangerous predecessors"
  is automatic. Sparseness is the *stratified* demand "≤ ℵ_n of them with window ≤ ℵ_n".

## O2. Static sparseness and the hierarchy

**Definition (SpK).** There are a well-order ◁ of ω^η and k: ω^η → η such that (i) k(f) = k(g) and f ≠ g imply
agree(f, g) ≠ ∅, and (ii) for every f and n, |{g ◁ f : k(g) = k(f), |agree(f, g)| ≤ ℵ_n}| ≤ ℵ_n.

**Lemma O2 [PROVED].** (SpK) implies FABLE9's (S), with the same k. So by FABLE9 Lemma A1 (refereed in OPP §6),
Opponent wins 𝔊_η, 𝔊^T_η and 𝔊^{T,W}_η with a static strategy.

(S) says: there are k: ω^η → η and υ: ω^η → ω1^η such that every N_η-edge f ~ g with k(f) = k(g) has some
ξ ∈ agree(f, g) with υ_f(ξ) ≠ υ_g(ξ), and same-label pairs never have empty agreement.

*Proof.* Define υ_f by recursion along ◁.
- Let P(f) = {g ◁ f : k(g) = k(f), |agree(f, g)| < η}. Split it into Q_0(f) = {g ∈ P(f) : |agree| ≤ ℵ0} and
  Q_n(f) = {g ∈ P(f) : ℵ_{n−1} < |agree| ≤ ℵ_n} for n ≥ 1. By (ii), |Q_n(f)| ≤ ℵ_n.
- For g ∈ Q_0(f), let j(g) be any point of agree(f, g), which is nonempty by (i). These points form a countable set.
- For n = 1, 2, … enumerate Q_n(f) in type ≤ ω_n, and choose j(g) ∈ agree(f, g) different from every point chosen
  so far. Fewer than ℵ_n points have been chosen: countably many for Q_0, ≤ ℵ_{n−1} for the Q_m with 1 ≤ m < n,
  and < ℵ_n so far inside Q_n. And |agree(f, g)| ≥ ℵ_n.
- So each point ξ is j(g) for countably many g ∈ Q_0(f) and at most one other g. Let υ_f(ξ) ∈ ω1 avoid the countably
  many values υ_g(ξ) with j(g) = ξ.
- Let f ~ g in N_η with k(f) = k(g), say g ◁ f. Then g ∈ P(f), and υ_f(j(g)) ≠ υ_g(j(g)) with j(g) ∈ agree(f, g).
  Condition (i) is the nonempty clause of (S). ∎

**The hierarchy [implications PROVED; converses open unless stated].**
- (K) (χ(N_η) < η) ⇒ χ(N_η) ≤ η ⟺ symmetric sparse (O1) ⇒ (SpK) ⇒ (S) ⇒ Opponent wins 𝔊^{T,W}_η, 𝔊^T_η, 𝔊_η.
  - χ(N_η) ≤ η ⇒ (SpK): a proper colouring satisfies (SpK) for every ◁.
  - (SpK) ⇒ (S) is Lemma O2, and (S) ⇒ win is FABLE9 A1.
- Also χ(N^C) ≤ η for one C ⇒ (S) (FABLE9, PROVED there).
- Under □_η (so CI_η), "Opponent wins with labels alone" ⟺ χ(N_η) ≤ η (p1175e Cor 8.3).
- *Remark (not a proved non-implication).* (SpK) does not obviously give a sparse labelling of 𝔖^0. Distinct game rows can share the same D_1-trace g, and
  ℵ_{n+1} of them may sit at agreement ≤ ℵ_n from f. (SpK) wins through the static reply of (S) instead.
- **Models ruled out.** In every GCH model of (S) at ℵ_ω, Opponent wins 𝔊^{T,W}_η, so no Row win at ℵ_ω and no
  cofinality-ω route there. This covers χ(N_η) ≤ η and χ(N^C) ≤ η. But no GCH model of either is known at ℵ_ω;
  p1175e Prop 8.4 is vacuous there (see O0 (2)).
- I know no model of □_{ℵ_ω} + GCH in this class. In L it is open (p1175d Q2). In L[K] and L[K][G_P] the symmetric
  form fails (O1), and (SpK) and (S) are open.

**What a LABEL-type refutation of (SpK) would need [SKETCH].** ◁ is arbitrary, so Opponent can put the top α
◁-first among its captures. Then each capture x has the single ◁-earlier partner α, and nothing fails. A refutation
of (SpK) must therefore produce, inside one label class, a configuration in which some vertex is ◁-late. K_{ℵ_{n+1},
ℵ_{n+2}} inside the graph {agreement ≤ ℵ_n} is such a configuration: for every well-order, *some* vertex (on either side;
if the big side comes first, a small-side vertex is late) has ≥ ℵ_{n+1} earlier neighbours [referee correction]. LABEL's one-top fusion does not build it.

## O3. The product obstruction

**Lemma O3 [PROVED; routine].** GCH.
- (a) Suppose there are κ < η and m_0 with χ(A(ω_m, ω_m)) ≤ κ for all m ≥ m_0. Then χ(N_η) < η.
- (b) Let H be LABEL's graph. Suppose there are κ < η and n_1 with χ(G^{(n)}) ≤ κ for all n ≥ n_1. Then
  χ(H) ≤ κ^{ℵ0} < η.
- Hence in L[K], for every κ < η the set {m : χ(A(ω_m, ω_m)) > κ} is infinite. In L[K][G_P], for every κ < η the
  set {n : χ(G^{(n)}) > κ} is infinite.

*Proof.*
- (a) Partition η into blocks P_m with |P_m| = ℵ_m, and let c_m properly colour A(ω_m, ω_m) with ≤ κ colours.
  - Colour f by ⟨(f↾P_m)_{m<m_0}, (c_m(f↾P_m))_{m≥m_0}⟩. There are ≤ ℵ_{m_0} · κ^{ℵ0} < η colours (GCH).
  - Let f ≠ g have the same colour. For each m ≥ m_0, f↾P_m and g↾P_m are equal or non-adjacent, so they agree on
    ℵ_m points. Hence |agree(f, g)| ≥ η, and f, g are not N_η-adjacent.
- (b) Colour v by ⟨c_n(h_v(n)) : n ≥ n_1⟩. An H-edge of level i has {h_u(n), h_v(n)} ∈ G^{(n)} for every n ≥ i,
  so the colours differ at n = max(i, n_1).
- The consequences follow:
  - in L[K], χ(N_η) = λ (Theorem D) contradicts (a) on every tail;
  - in L[K][G_P], χ(H) > η (LABEL 4.4) contradicts (b).
  - P adds no new subsets of ω_{n+1} (RAISING), so these graphs and their colourings are the same in L[K] and
    L[K][G_P]. ∎
- This is the regular-width side of [D, (Q2)]; compare p1175e §6 on (K′_reg). It is not new in substance. It shows
  that no Opponent labelling computed blockwise from bounded colourings of the regular widths can even be proper.

## O4. The balance law

**Theorem O4 (balance law) [PROVED].** Assume GCH and □_η, with ρ satisfying LIT-ρ, and lev as above. Parts (b)
and (c) use only (a), so they hold for any lev: [λ]² → ω∖{0} with the counting property (a); such a lev exists in
ZFC (FABLE9 A2).
- **(a) ρ-count.** For every a < λ and k ≥ 1, |{b < a : lev(b, a) ≤ k}| ≤ ℵ_k.
- **(b) Windows at the level make every labelling with row 0 private sparse.** Let Row play fixed rows with targets T_a, and suppose
  |J_ba| ≥ ℵ_{lev(b,a)} for every targeted dangerous pair with b ≥ 1 (b ∈ T_a). Give row 0 a private label and label the other
  rows arbitrarily. That labelling is sparse on the targeted pairs, so Opponent wins 𝔊^T_η against this Row (Theorem
  M, targeted form).
- **(c) Unbalance is sub-level.** Let k be any labelling. Suppose that at a, for some n, the set
  S = {b < a : b ∈ T_a, k_b = k_a, (b, a) dangerous, |J_ba| ≤ ℵ_n} has size > ℵ_n (sparseness fails at (a, n)).
  Then all but ≤ ℵ_n members b of S have lev(b, a) ≥ n + 1, and so window |J_ba| ≤ ℵ_n ≤ ℵ_{lev(b,a)−1}.
- **(d) LABEL's captures are balanced.** In LABEL 4.4, or in the level-jump fusion of OPP §4:
  - a vertex x captured at a stage of B_m lies in M′^{(m+1)} and has lev(x, α) ≥ m + 1 (≥ m + d + 1 with a jump of
    depth d);
  - so for each k the captures of level ≤ k number ≤ |M′^{(k)}| = ℵ_k, which is also what (a) gives;
  - so a window bound of the form |J_xα| ≤ ℵ_{lev(x,α)} (Theorem B realisation rows), or ≤ ℵ_{lev−d} for H^{(d)},
    can never exhibit more than ℵ_k captures with window ≤ ℵ_k.

*Proof.*
- (a) {b < a : ρ(b, a) < ω_k} = ⋃_{ν<ω_k} {b : ρ(b, a) ≤ ν}. By LIT-ρ (a) each piece has size ≤ |ν| + ℵ0 ≤ ℵ_{k−1},
  so the union has size ≤ ℵ_k.
- (b) Fix a ≥ 1 and n. A targeted same-label dangerous b with |J_ba| ≤ ℵ_n has ℵ_{lev(b,a)} ≤ ℵ_n, so
  lev(b, a) ≤ n, and by (a) there are ≤ ℵ_n such b. Windows are nonempty, since |J_ba| ≥ ℵ_1, and row 0 is alone in
  its label. Apply Theorem M to the targeted pairs.
- (c) By (a), at most ℵ_n members of S have lev ≤ n. The others have lev ≥ n + 1.
- (d) In LABEL the witnesses x_ν are chosen in M′^{(n+1)} (Theorem 4.4, colour task), and Lemma 4.3(d) gives
  lev ≥ n + 1. |M′^{(k)}| = ℵ_k by SCP_ω (a). For the jump see OPP Theorem 4.1. ∎

- This replaces OPP Observation 3.2 (SKETCH) by a theorem. It is elementary. Its content is (c): **Row's only way to
  beat a sparse labelling is ℵ_{n+1} same-label targets of one vertex whose windows are below their ρ-level.**
  FABLE9 A2 is the special case of (b) without targets.
- In phase 1 I guessed that a Chang-type configuration would be needed to beat the balance. That guess was never
  written as a claim, and Theorem O5 supersedes it: the unbalance can come from the rows, not from the models.

## O5. Sub-level rows defeat every sparse labelling in L[K][G_P]

**Theorem O5 [PROVED relative to LABEL Theorem 4.4 and its ingredients: SCP_ω, LIT-ρ, ALIGN F1–F3].** Work in
L[K][G_P], with H, ρ and lev as in LABEL, and with rows (z_a : a < λ). Let I ⊆ ω∖{0} be infinite, and assume:
- **(SL_I)** every H-edge b < a with lev(b, a) ∈ I has |J_ba| ≤ ℵ_{lev(b,a)−1}.

Let Row play these rows with targets T_a = {b < a : {b, a} ∈ H}. Then for every labelling k: λ → η there are
α < λ and m ≥ 1 such that ℵ_{m+1} many b ∈ T_α have k(b) = k(α) and |J_bα| ≤ ℵ_m. So no labelling is sparse on the
targeted pairs, and Row wins 𝔖^{0,T} (hence 𝔖^0).

**Realisation instance [PROVED].** (SL_I) holds for the realisation rows z_a(c, ξ) = ⟨Ψ(a)(ψ_a(c)), Ψ(a)(ξ)⟩
(p1175e Lemma 8.1, with ψ_a built as in p1175e Lemma 8.2 from the same ρ that defines H and lev) when Ψ: λ → ω^η satisfies |agree(Ψ(b), Ψ(a))| < ℵ_{lev(b,a)}
for every H-edge b < a with lev(b, a) ∈ I.
- By p1175e Lemma 8.1, J_ba ⊆ (ψ_b⁻¹[A] ∪ Δ) × A, with A = agree(Ψ(b), Ψ(a)) and
  Δ = {c < b : ψ_a(c) ≠ ψ_b(c)}.
- By the proof of p1175e Lemma 8.2, Δ ⊆ {c < b : ρ(c, b) ≤ ρ(b, a)}. So |Δ| ≤ |ρ(b, a)| + ℵ0 ≤ ℵ_{i−1} when
  lev(b, a) = i.
- And |A| < ℵ_i means |A| ≤ ℵ_{i−1}. So |J_ba| ≤ ℵ_{i−1}.
- Row 0 (D_0 = ∅) is harmless: a targeted same-label pair (0, a) has an empty window, which only helps Row.

*Proof of Theorem O5.* Let ċ be a P-name and p ⊩ "ċ: λ → η". We find r′ ≤ p that forces the conclusion for ċ.
Density then gives the theorem in L[K][G_P]. The rows and Ψ are not used in the construction; (SL_I) is applied in
the extension at the end.

1. Run the proof of LABEL Theorem 4.4 below p, with the same parameters. This gives the staircase, the stable sets
   U*_n, the models M′_ν, the fusion ⟨p_ν, w_ν : ν < ℵ_ω⟩, the top α and the condition r. Let r′ ≤ r decide
   ċ(α) = κ, and let n_0 be least with κ < ω_{n_0}.
2. **κ ∈ U*_m for every m ≥ n_0.** This is the stable-class argument of LABEL ("α lies in every stable class"), run
   at level m instead of n_0:
   - r′ ≤ q*_m, and y*_m <_{m+1} α;
   - min C^{(i)}_{h_α(i)} > g*_m(i) for i ∈ I_m;
   - r′ ⊩ ċ(α) = κ, and κ < ω_m.
   So κ ∈ U_m(r′, y*_m, g*_m) ⊆ U*_m by Lemma 4.1 (CS_m).
3. Fix m ≥ max(n_0, 1) with m + 1 ∈ I; this is possible because I is infinite.
   - **The task (m, κ) recurs ℵ_{m+1} times in B_m.** For ξ ∈ B_m we have (m, κ) ∈ M′_ξ ∩ X, since ω_{m+1} ⊆ M′_ξ
     (SCP_ω (a)), and e′_ξ maps ω_{m+1} onto M′_ξ ∩ X. So there is β_ξ < ω_{m+1} with e′_ξ(β_ξ) = (m, κ).
   - The block-m pairing (LABEL Lemma 3.1 bookkeeping) assigns the pair (ξ, β_ξ) to the stage
     ν_ξ = ω_m + π⁻¹(ξ, β_ξ) ∈ B_m, whose task is (m, κ).
   - Distinct ξ give distinct stages, and |B_m| = ℵ_{m+1}.
4. At each stage ν = ν_ξ the colour-task clause of the fusion runs; it does not care whether the task occurred
   before.
   - It gives x_ν ∈ M′^{(m+1)} with w_ν <_{m+1} x_ν, a condition r_ν with p_{ν+1} ≤ r_ν ⊩ ċ(x_ν) = κ, and the
     attachment gives ρ(x_ν, w_{ν+1}) = 0.
   - So w_ν < x_ν < w_{ν+1}. The x_{ν_ξ} (ξ ∈ B_m) are therefore pairwise distinct, and all are < α.
   - Since r′ ≤ r ≤ p_{ν+1}, r′ forces ċ(x_ν) = κ = ċ(α).
5. **lev(x_ν, α) = m + 1 exactly.**
   - ν ≥ ω_m, so Lemma 4.3(d) gives ρ(x_ν, α) ≥ ν + 1 ≥ ω_m.
   - By LIT-ρ (b), ρ(x_ν, α) ≤ max(ρ(x_ν, w_{ν+1}), ρ(w_{ν+1}, α)) = ρ(w_{ν+1}, α). This is < ω_{m+1} by Lemma 4.3(b),
     since ν + 1 < ω_{m+1}.
   - So ω_m ≤ ρ(x_ν, α) < ω_{m+1}.
6. **{x_ν, α} is an H-edge.** This is the "Edges" paragraph of LABEL 4.4: for every i ≥ lev(x_ν, α) = m + 1 we have
   i ∈ I_m, and h_{x_ν}(i) = t_ζ(i) ∈ N^{(i)}_{χ(i)} = N^{(i)}_{h_α(i)} (SCP_ω (c)). So x_ν ∈ T_α.
7. In any generic extension containing r′, steps 4–6 and (SL_I) hold, with lev = m + 1 ∈ I, and ℵ_{m+1} is
   unchanged because P preserves cardinals (RAISING). So the ℵ_{m+1} vertices
   x_{ν_ξ} are targeted predecessors of α with k(x_ν) = k(α) and |J_{x_ν α}| ≤ ℵ_m. ∎

**Corollary O5′ (FABLE9's Conjecture (Opp) fails for sub-level rows) [PROVED relative to O5].** In L[K][G_P], let
the rows satisfy (SL_I) for an infinite I; for example, take the realisation rows of the Φ of O6 under (AD^G_i) for
infinitely many i. Then FABLE9's Conjecture (Opp) fails for them.
- Suppose (Opp) held for them, with some lev and some partition λ = ⋃_m S_m with χ(Γ″_m↾S_m) ≤ η.
- Reading of (Opp): it is stated for ⟨f_a⟩ ⊆ ω^η. Read it for the rows z_a (the realisation rows of f_a = Φ(a)).
  If windows are instead read as agree(f_b, f_a), take f_a = Φ(a) directly: O5 uses the rows only through (SL_I),
  and Φ's agreements satisfy it (referee).
- Give row 0 a private label (OPP §6). The labels (m, z_a↾X_m, c(a)) of FABLE9 A2's corollary (c colours
  Γ″_m↾S_m) would then give every same-label
  dangerous pair |J_ba| ≥ ℵ_{lev(b,a)}. If lev(b, a) ≤ m this comes from |J_ba| ≥ |X_m| = ℵ_m; otherwise it holds
  because the pair is not a Γ″_m-edge.
- By the counting property of lev, such a labelling is sparse (Theorem M, special case "A2"), which contradicts O5. ∎
- So (Opp), which FABLE9 proposed as *the* obstruction, is not a theorem of GCH + □ unless (Q-AD) has a negative
  answer in L[K][G_P] (or, more generally, unless (SL_I) rows never exist there).

**Corollary O5″ (the chromatic number of H lives on every infinite set of levels) [PROVED relative to LABEL 4.4].**
In L[K][G_P], for I ⊆ ω∖{0} let H_I be the set of H-edges whose level lies in I. Then χ(H_I) > η iff I is infinite.
- (⇐) Steps 1–6 of the proof of O5 use no property of the rows. Given a name ċ and p ⊩ "ċ: λ → η", pick one
  m ≥ max(n_0, 1) with m + 1 ∈ I; one stage with task (m, κ) suffices. This gives an edge {x_ν, α} of level exactly
  m + 1, which lies in H_I, and r′ ≤ p forces it monochromatic. Density gives χ(H_I) > η in L[K][G_P].
- (⇒) If I ⊆ [1, M], every edge of H_I has level ≤ M, so it is adjacent at coordinate M:
  {h_u(M), h_v(M)} ∈ G^{(M)}. Adjacent vertices of G^{(M)} are distinct, so v ↦ h_v(M) ∈ ω_{M+1} is a proper
  colouring. Hence χ(H_I) ≤ ℵ_{M+1} < η.
- So Opponent cannot ignore any infinite set of levels. O5 strengthens (⇐) from "a monochromatic edge" to "ℵ_{m+1}
  same-label neighbours with small windows", and that strengthening is where the sub-level rows are needed.

**Level-jump version [SKETCH].** For H^{(d)} (adjacency required at j ≥ max(1, lev − d)), run the fusion of OPP
Theorem 4.1. Then, with rows whose windows on H^{(d)}-edges of level i ∈ I are ≤ ℵ_{i−d−1}, the same proof works
*if* the captures have lev(x, α) = m + d + 1 exactly. OPP Theorem 4.1 proves only ≥. Rows for H^{(d)} with windows
≤ ℵ_{lev−d} (the analogue of Theorem B) are again balanced (O4 (d)).

## O6. Theorem B⁺: where sub-level rows would come from

**(AD^G_i).** For a graph G on ω_{i+1}: there is F_i: ω_{i+1} → ω^{ω_i} with |agree(F_i(δ), F_i(δ′))| < ℵ_i for every
edge {δ, δ′} ∈ G.

**Proposition O6 [PROVED relative to the proof of p1175f Theorem 4.2 (Theorem B)].** Assume □_{ℵ_ω} with ρ, and let
H on λ satisfy hypothesis (A) of p1175f §4. Suppose every H-edge u < v of level i has {ht_i(u), ht_i(v)} ∈ G_i,
for graphs G_i on ω_{i+1}. LABEL's H has this property with G_i = G^{(i)}, since adjacency holds at every
coordinate ≥ lev. Let I ⊆ ω∖{0}, and for i ∈ I let F_i witness (AD^G_i) for G_i. Then there is Φ: λ → ω^η such
that every H-edge has Φ(u) ≠ Φ(v) and |agree(Φ(u), Φ(v))| ≤ ℵ_lev, with < ℵ_lev when lev ∈ I.

*Construction.* Take Theorem B's blocks P_j ≅ ω_j, colourings d^j_ζ and copies, and change only the "above height"
values at blocks i ∈ I:
- for i ≥ 2, R_i(v)(ζ) = 2·⟨d^i_ζ(v), F_i(ht_i(v))(ζ)⟩ for ht_{i−1}(v) < ζ < ω_i, where ⟨·,·⟩ is a pairing on ω;
- for i = 1, R_1(v) = F_1(ht_1(v)), instead of 0.
The copy clause is unchanged: R_j(v)(ζ) = 2·R_{j−1}(v)(e^{j−1}_v(ξ^v_ζ)) + 1 for ζ ≤ ht_{j−1}(v). It now copies the
modified R_{j−1}.

*Proof.*
- **Theorem B's bounds survive.** Fix an edge of level i′, and a block j ≥ i′ + 1.
  - Range ζ > s_v: equal pairs would force equal d-values, and d^j_ζ(u) ≠ d^j_ζ(v). So there is no agreement.
  - Range s_u < ζ ≤ s_v: one value is even and the other odd.
  - Range ζ ≤ s_u: the copy identity "R_j(u)(ζ) = R_j(v)(ζ) iff e_u(ξ) ∈ agree(R_{j−1}(u), R_{j−1}(v))" is
    structural, so it holds for the modified blocks.
  - Hence a_j ≤ |Inc| + 1 + a_{j−1} as before, for j ≥ i′ + 1, and a_j ≤ |P_j| for j ≤ i′.
  - So |agree| ≤ ℵ_{i′}, and Φ(u) ≠ Φ(v) at block i′ + 1 above s_v.
- **The improved Inc bound.** Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)} and ρ̄(u, v) < ω_{i′} (p1175f Lemma 4.1(iii)). So
  (a) for ρ̄, as used in p1175f, gives |Inc| ≤ |ρ̄(u, v)| + ℵ0 ≤ ℵ_{i′−1}. p1175f states the weaker ≤ ℵ_{i′}, which
  suffices there but not here.
- **Level i ∈ I.** Fix an edge u < v of level i ∈ I.
  - For blocks j < i, a_j ≤ |P_j| ≤ ℵ_{i−1}.
  - For block i ≥ 2, the coordinates ζ ≤ max(ht_{i−1}(u), ht_{i−1}(v)) are ≤ ℵ_{i−1} many, since heights are < ω_i.
    Above both heights, agreement of the pairs forces F_i(ht_i(u))(ζ) = F_i(ht_i(v))(ζ). Since
    {ht_i(u), ht_i(v)} ∈ G_i, there are < ℵ_i such ζ. So a_i < ℵ_i.
  - For block i = 1, a_1 = |agree(F_1(ht_1 u), F_1(ht_1 v))| ≤ ℵ0.
  - For blocks j > i, a_j ≤ ℵ_{i−1} + 1 + a_{j−1}.
  - So every a_j ≤ μ := max(ℵ_{i−1}, a_i) < ℵ_i (with ℵ_{i−1} read as ℵ0 when i = 1), and Σ_j a_j ≤ ℵ0 · μ < ℵ_i. ∎

**Corollary O6′ [PROVED relative to O5, O6].** In L[K][G_P], suppose (AD^G_i) holds for G^{(i)} for infinitely many
i. Then Row wins 𝔖^{0,T} with the realisation rows of the Φ of O6.
- LABEL's H satisfies (A), which is how Theorem D uses Theorem B.
- The (AD^G_i) witnesses of L[K] remain witnesses in L[K][G_P], since P adds no new subsets of ω_{i+1}.

**Status of (AD^G_i).**
- For i = 1: G^{(1)} exists only in L[K] and L[K][G_P]. There (AD^G_1) holds, because the clique witness of
  Lemma O7 (c) (a Kurepa family from L) serves every graph on ω_2.
- For i ≥ 2 it is open. The clique form is false (O7 (a)), but G^{(i)} has no uncountable clique: its initial
  segments are countably chromatic (NOTK 7.3), and a clique of size ℵ1 lies in one initial segment.
- The known necessary condition (O7 (b)) holds for G^{(i)}. This is the concrete question (Q-AD) below.

## O7. Almost-disjoint families on ω_ℓ, and I5

**Lemma O7 [PROVED; (a), (b) elementary and essentially known, cf. [D, Lemma 8.5(c)]].**
- **(a)** (ZFC.) For ℓ ≥ 2, every family F of functions ω_ℓ → ω with |agree(f, g)| < ℵ_ℓ for all distinct f, g ∈ F is
  countable.
- **(b)** (ZFC.) For ℓ ≥ 1, if a graph G admits a map φ: G → A(ω_ℓ, ω_ℓ), meaning adjacent vertices go to functions
  agreeing on < ℵ_ℓ points, then every subgraph of G on < ℵ_ℓ vertices is countably chromatic.
- **(c)** In L there is a family of ℵ_2 functions ω_1 → ω with pairwise countable agreement. It remains such a family
  in every extension of L that preserves ℵ_1 and ℵ_2, for example L[K] and L[K][G_P].

*Proof.*
- (b) Let W have < ℵ_ℓ vertices. For each edge {u, v} of G↾W, agree(φ(u), φ(v)) is a subset of ω_ℓ of size < ℵ_ℓ,
  hence bounded, say by β_{uv}. There are < ℵ_ℓ edges (|W|² < ℵ_ℓ), and ω_ℓ is regular, so γ* = sup β_{uv} < ω_ℓ.
  Colour w ∈ W by φ(w)(γ*). Adjacent u, v get φ(u)(γ*) ≠ φ(v)(γ*), because γ* ∉ agree(φ(u), φ(v)).
- (a) If F were uncountable, take F_0 ⊆ F of size ℵ1 < ℵ_ℓ, a clique in the agreement graph. By (b), with ℓ ≥ 2,
  it is countably chromatic. But K_{ℵ1} is not. Directly: at γ* the ℵ1 functions take pairwise distinct values in ω,
  which is impossible.
- (c) Take a Kurepa tree T ⊆ ω_1^{<ω_1} in L, with countable levels and ℵ_2 cofinal branches. Fix injections
  c_ν: T_ν → ω of the levels, and put f_b(ν) = c_ν(b(ν)) for a branch b. Then agree(f_b, f_{b′}) = {ν : b(ν) = b′(ν)},
  which is a countable initial segment of ω_1 for b ≠ b′. Agreement and distinctness are absolute, and so is the
  cardinality ℵ_2 when ℵ_2 is preserved. ∎

**Consequence for FABLE9 I5 [PROVED].**
- I5 asks for blocks indexed by small sets, carrying families of functions with pairwise small agreement, to separate
  the T_{j−1}-heights. By (a), such a family on a block of size ℵ_ℓ with ℓ ≥ 2 is countable, whenever the agreement
  is below the block size. So it gives only a countable colouring, and cannot separate the ℵ_{j−1} (or more)
  vertices it must separate.
- The pairwise (AD) form of I5 therefore exists only at the first step, the block ω_1. There the Kurepa family of
  (c) supplies the family half of I5's "first checkable lemma" in L. The other half, that the family properly
  colours H_2↾L, is not addressed here.
- From the next step on, only the graph form (AD^G) can work, with small agreement required only across edges of
  G^{(i)}. This is exactly the hypothesis of O6.
- Level 1 alone does not feed O5, whose proof needs infinitely many levels. That Opponent then escapes, by using
  labels of large level, is heuristic: no sparse labelling against rows with I = {1} is proved.

## O8. Open questions (Opponent side)

- **(Q-AD)** In L[K], does G^{(i)} map into A(ω_i, ω_i) for infinitely many i ≥ 2? A yes kills the υ ≡ 0 sparse
  Opponent (O6′) and refutes FABLE9's (Opp) there (O5′).
  - A no for every i ≥ 2 closes only the B⁺ route. Row would then need sub-level windows on the captured edges only
    (Q-bal), or rows of another kind.
  - For the model-building side (p1175guess): one could try to force the C-sequences of Q_i together with an
    ω_i-chain decomposition as in O8.2, while keeping SCP_ω. I have not checked whether the side condition kills
    the captures [HOPE].
- **(Q-SpK)** Is (SpK), or (S), consistent with GCH + □_{ℵ_ω}? Does either hold in L?
- **(Q-bal)** For Theorem-B rows in L[K][G_P], with targets the H-neighbours: is there a sparse labelling? By O4 (c)
  a refutation needs ℵ_{k+1} sub-level windows at one vertex. So the question is whether the colourings d^j_ζ of
  Theorem B can be chosen so that the block-lev agreement of the captured edges drops below ℵ_lev. That is a
  capture-time version of (AD^G).

**Remark O8.1 (the compression question; where "one cardinal short" lives) [PROVED, one line each].**
- *One level up is free.* Every graph G on ω_{i+1} whose initial segments are countably chromatic maps into
  A(ω_{i+1}, ω_{i+1}). Let c_ζ properly colour G↾ζ, and put F(δ)(ζ) = c_ζ(δ) for δ < ζ < ω_{i+1}, and 0 for ζ ≤ δ.
  An edge δ′ < δ agrees only at coordinates ≤ δ, a bounded set.
  - REPLY Obs 3.7 uses exactly this at coordinate ℓ − 1: block ℓ has size ℵ_ℓ, it indexes the initial segments of
    G^{(ℓ−1)}, which lives on ω_ℓ, and this is why H′ needs adjacency one coordinate lower.
- *(AD^G_i) asks for the same one level down*, into A(ω_i, ω_i), for G = G^{(i)}. That is the only way, via O6, to
  separate block i using the adjacency at coordinate i that H-edges actually have.
- *The compression at level 1 is free in L*: by O7 (c), every graph on ω_2 maps into A(ω_1, ω_1) there.
- *From level 2 on, it must use the graph* (O7 (a)).
- *A necessary condition (any graph; stated for LHR graphs) [referee fixes applied].* For every β and every set A
  of fewer than ℵ_i neighbours of β, the column sets {F(α)(ζ) : α ∈ A} must omit a value, namely F(β)(ζ), for all ζ on
  a tail of ω_i: the countably many agreement bounds of a countable
  set have a supremum < ω_i (ω_i is regular and uncountable), and F(β)(ζ) avoids the whole column there. So a recursive construction of F must
  control columns of countable families, not just pairs.
- **Lemma O8.2 (a reformulation of (AD^G)) [PROVED].** For i ≥ 1 and any graph G, G maps into A(ω_i, ω_i) iff
  E(G) = ⋃_{ζ<ω_i} E_ζ for an increasing chain of countably chromatic spanning subgraphs E_ζ (edge unions; the vertex
  form below is sufficient only).
  - (⇒) Put E_ζ = {uv ∈ E(G) : agree(F(u), F(v)) ⊆ ζ}. The chain increases. Every edge lies in some E_ζ, because
    agreement < ℵ_i means bounded in the regular ω_i. And v ↦ F(v)(ζ) properly colours E_ζ.
  - (⇐) Let c_ζ properly colour E_ζ, and put F(v)(ζ) = c_ζ(v). An edge of E_{ζ_0} lies in every E_ζ with ζ ≥ ζ_0,
    so its ends agree only below ζ_0. ∎
  - *Sufficient vertex form:* an increasing chain ⟨L_ζ : ζ < ω_i⟩ of vertex sets with union V(G) and every G↾L_ζ
    countably chromatic. Take E_ζ = E(G↾L_ζ). This is Theorem B's device, with L_ζ the vertices of height < ζ in a
    tree of height ω_i.
  - So (Q-AD) asks whether the LHR graph G^{(i)} on ω_{i+1} is an increasing ω_i-union of countably chromatic
    graphs, one cardinal below the trivial ω_{i+1}-union by initial segments.
  - *A density remark [SKETCH; reworded after the referee].* Density arguments do work against names. The generic
    can add new points α_n one at a time and decide F(α_n) each time, using the strategic closure of Q_i. But the
    name picks the values F(α_n)(ζ) after α_n is placed, so the generic cannot force the columns to cover ω. Also,
    to put a set A with no maximum into N_β with sup A < β, A must already lie in C_{sup A} (⊑-coherence). So I see
    no genericity argument against (Q-AD).
- *Why captures do not decide (Q-AD) [SKETCH].* A capture argument against G^{(i)} → A(ω_i, ν) works as follows.
  - Run a LABEL-style fusion of length ω_i.
  - The "colour" of the top χ is F(χ). A task (Z, s), with Z ⊆ ω_i and s: Z → ω, captures t ∈ N_χ with
    F(t)↾Z = s.
  - Stable classes ensure that the task (Z, F(χ)↾Z) was handled.
  - For ν = ω the tasks have countable Z: there are ℵ_i^{ℵ0} = ℵ_i of them, which fits in M′. So this should refute
    G^{(i)} → A(ω_i, ω).
  - For ν = ω_i the tasks need unbounded Z: there are ℵ_{i+1} of them, one cardinal too many. This is the "one
    cardinal short" of REPLY Obs 3.6 again, now as a compression problem.
- **The "one cardinal short", proved (referee's suggestion) [PROVED; routine, [D, Lemma 8.5(a)]].** Let ν < ω_i. If
  G maps into A(ω_i, ν) by F, then v ↦ F(v)↾ν is a proper colouring with ≤ 2^{|ν|} ≤ ℵ_i colours: equal restrictions
  agree on ν, so the pair is not an edge of A(ω_i, ν). Hence χ(G^{(i)}) > ℵ_i would refute G^{(i)} → A(ω_i, ν) for
  every ν < ω_i. At ν = ω_i the same bound is 2^{ℵ_i} = ℵ_{i+1}, the number of vertices, and it gives nothing.
  Whether χ(G^{(i)}) > ℵ_i holds at a given i is not claimed here. O3 says only that, for each κ < η, infinitely many
  n have χ(G^{(n)}) > κ.
- **The natural chain fails [SKETCH; standard generic-ladder argument].**
  - Take the chain by position in the ladder, E_ζ = {α ∈ N_β : otp(C_β ∩ α) < ζ}.
  - Its first member already contains the ladder part {α ∈ N_β : otp C_β = ω}. In L[K] that part is not countably
    chromatic.
  - The proof: stabilise the set K* of colours of fresh vertices (min C > γ) over ω steps. Build a new top β with
    C_β = {α_n} of fresh points whose colours run through K*. The colour of β lies in K*, which gives a monochromatic
    edge.
  - Row may discard these edges and keep only the edges at tops of order type ω_i, since LABEL's captures use only
    those (C_{χ(i)} has type ω_i) [SKETCH]. But the same argument, with {α_n} placed as the ω-th initial part of a
    type-ω_i club, kills the position chain there too.
  - So a decomposition for (Q-AD) must split the edges at one ladder across the chain by some other parameter.
- **Proposition O8.4 (the coordinate graphs are maximally chromatic) [PROVED; refereed, CORRECT WITH FIXES;
  probably a special case of LHR's incompactness results, direct proof given].** In L[K] and in L[K][G_P], χ(G^{(i)}) = ℵ_{i+1} for every i ≥ 1. With the "one cardinal short" bullet above,
  G^{(i)} ↛ A(ω_i, ν) for every ν < ω_i, so (Q-AD) is *exactly* the boundary case ν = ω_i.
  - *Reduction.* Factor L[K] = L[K_{>i}][K_i][K_{<i}] (product lemma).
    - Q_{>i} is ω_{i+2}-strategically closed over L. So it adds no sequences of length ≤ ω_{i+1}. Hence Q_i^W = Q_i^L,
      and Q_i is still ω_{i+1}-strategically closed in W = L[K_{>i}], with the same explicit strategy (Lemma 7.1(b)).
      By the product lemma K_i is Q_i-generic over W, and K_{<i} is generic over W[K_i].
    - |Q_{<i}| ≤ ℵ_i (Lemma 7.1(c)). A forcing of size ≤ ℵ_i preserves "χ > ℵ_i": colour v by a pair (p, k) with
      p ≤ p_0 ⊩ ċ(v) = k, where p_0 forces ċ proper; this is proper (cf. p1175e Prop 7.9(b)).
    - P adds no subsets of ω_{i+1}, so L[K][G_P] has the same colourings of G^{(i)}.
    - So it suffices to show: in W = L[K_{>i}], Q_i forces χ(G^{(i)}) > ℵ_i.
  - *Stable colours.* Let ċ be a Q_i-name and q ⊩ "ċ: ω_{i+1} → ω_i".
    - Call α *fresh above γ* in r if α ≤ γ_r and min C^r_α > γ.
    - Let U(q′) be the set of k < ω_i such that for every r ≤ q′ and every γ < ω_{i+1} there are r′ ≤ r and α fresh above γ in
      r′ with r′ ⊩ ċ(α) = k. U(q′) grows as q′ shrinks.
    - Run a play of length ω_i of the strategic-closure game below q. At stage k, if k ∉ U(current), move to a
      blocker r_k with bound γ_k: no extension of r_k forces a vertex fresh above γ_k to have colour k.
    - Let q* be a lower bound, U* = U(q*) and γ* = sup_k γ_k < ω_{i+1}. Every k ∉ U* is blocked below q* above γ*.
  - *Fusion of length ω_i.*
    - U* ≠ ∅: extend q* by a point fresh above γ* and decide its colour, which is then not blocked. Start from q*
      and enumerate U* as ⟨k_ζ : 1 ≤ ζ < ω_i⟩, with repetitions.
    - At stage ζ, with current condition r_ζ, use k_ζ ∈ U(q*) with γ = max(γ_{r_ζ}, γ*). This gives r′ ≤ r_ζ and
      t_ζ fresh above γ with r′ ⊩ ċ(t_ζ) = k_ζ (for ζ = 0, any fresh t_0 above γ). Let r_{ζ+1} = r′. So
      γ_{r_ζ} < t_ζ ≤ γ_{r_{ζ+1}}.
    - At limits λ ≤ ω_i take the union and add the top η_λ = sup_{ζ<λ} t_ζ with
      C_{η_λ} = {t_ζ : ζ < λ} ∪ {η_{λ′} : λ′ < λ limit}. This is a condition, as in NOTK Lemma 7.1(b) and LABEL's
      fusion: the accumulation points are the η_{λ′}, and C_{η_{λ′}} = C_{η_λ} ∩ η_{λ′}.
    - Let χ = η_{ω_i}.
  - *The monochromatic edge.*
    - For ζ ≥ 1, t_ζ ∈ C_χ and sup(C_χ ∩ t_ζ) (which is t_{ζ−1} or η_ζ) is ≤ γ_{r_ζ} < min C_{t_ζ}. Also
      sup(C_χ ∩ t_ζ) ≥ t_0 = min C_χ. So t_ζ ∈ N_χ.
    - Let r″ ≤ r_{ω_i} decide ċ(χ) = k. χ is fresh above γ* (min C_χ = t_0), so k is not blocked, and k ∈ U*.
    - So k = k_ζ for some ζ ≥ 1, and r″ forces ċ(t_ζ) = ċ(χ) on the edge {t_ζ, χ}. ∎
- I could not decide (Q-AD) in the time available.

## O9. Referee record

Blind referee: Claude Opus 5.5, read-only, no web, no code. Launched 13:09 CET, returned about 13:20 CET. It was
given the file paths and the list of items, not the author's conclusions. It opened LABEL, p1175e, p1175f, FABLE9 and
RAISING.

| Item | Verdict | Fix applied |
|---|---|---|
| O1 | CORRECT | — |
| O2 | CORRECT | — |
| Hierarchy | implications CORRECT; one **WRONG example** | see below |
| O3 | CORRECT | — |
| O4 | CORRECT | heading of (b) now says "row 0 private" |
| O5 | CORRECT | step 7 cites cardinal preservation |
| Realisation instance | CORRECT | ψ built from the same ρ as H and lev |
| O5′ | CORRECT WITH FIXES | row 0 private; reading of (Opp) stated; conditionality kept |
| O6 | CORRECT | — |
| O6′ | CORRECT | — |
| O7 (a)–(c) | CORRECT | — |
| Consequence for I5 | CORRECT WITH FIXES | "first checkable lemma" narrowed to the family half; "ℵ_j heights" corrected; "Opponent escapes at I = {1}" marked heuristic |

- **The WRONG example.** The example "an ω1-strongly compact κ ≤ ℵ_ω" (from p1175e Prop 8.4) describes no model. The
  referee's proof is now in O0 (2). Consequence: at ℵ_ω no GCH model of χ(N_η) ≤ η, or of (S), is exhibited. The
  "models ruled out" list is a class characterised by a hypothesis, and no member of it is known.
- "Exactly the GCH models of (S)" is changed to "at least", since the converse is open.
- "(SpK) does not give a sparse labelling of 𝔖^0" is now marked as a remark, not a proved non-implication.
- The O6 status bullet for i = 1 is reworded, since G^{(1)} lives in L[K], not in L.
- **SKETCH items.** The referee found none mislabelled. The (SpK)-refutation sketch had one false step ("some vertex
  of the big side"); it now says "some vertex, on either side".
- **Global verdict:** "All the PROVED mathematics checks out relative to LABEL 4.4, LIT-ρ and LHR `lemma1`. I found
  no failing step in O1–O7 or in O5′."
- **Second round (same referee, §O8).** Remark O8.1 "one level up is free": CORRECT. "Necessary condition":
  CORRECT WITH FIXES: it holds in any graph, for every set of < ℵ_i neighbours, and the omitted value is F(β)(ζ).
  Lemma O8.2: CORRECT, with "spanning subgraphs" and "vertex form sufficient only" made explicit. SKETCH "density
  remark": fair, reworded. SKETCH "why captures do not decide": fair. The referee supplied the proved form of "one
  cardinal short" via [D, 8.5(a)], now added. All fixes applied.
- **Third round (same referee).** Proposition O8.4: CORRECT WITH FIXES. The fixes: γ ranges over ω_{i+1}; U* ≠ ∅
  is justified; "p_0 forces ċ proper"; Q_i^W = Q_i^L and the product lemma are made explicit. All applied. The referee
  judges it very likely known (LHR), which is not checked, since the LHR source is not on disk.
- **Fourth round (same referee).** Corollary O5″: CORRECT, with cosmetic fixes ("one m"; r′ ≤ p and density made
  explicit; "any infinite set of levels"). All applied.
- Not refereed: the SKETCH "natural chain fails", and the (Q-AD) HOPE bullet.
