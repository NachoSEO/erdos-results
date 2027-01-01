# OPP.md: the Opponent side of the row game 𝔊_{ℵ_ω} (devil's advocate for Opponent)

Started 1 Jan 2027, 11:31 CET. Text only, no code run, no web used. Labels: **PROVED** (complete argument here,
self-checked; blind referee verdict in §7), **SKETCH**, **HOPE**. Notation as in p1175reply/REPLY.md and LABEL.md:
η = ℵ_ω, λ = η⁺, GCH; D_a = a × η; J_ba = agree(z_b, z_a) ∩ D_b; "dangerous" = |J_ba| < η; D_1 = {0} × η ≅ η.
lev, <_i, h_v(i), G^{(i)}, N^{(i)}_δ, SCP_ω, I_n = {i : i ≥ n+1} and blocks B_n = [ω_n, ω_{n+1}) as in LABEL.

## 0. Verdict

- **No Opponent win is proved**, in L[K], in L[K][G_P] or from ZFC + GCH + □_{ℵ_ω}. I found no argument that could give
  one, and §5 says exactly what such an argument would have to decide.
- **The reply layer reduces to a label-only problem** (Theorem M, PROVED). Opponent wins 𝔊_η, 𝔊^T_η and 𝔊^{T,W}_η as
  soon as he can label online so that every step a has, for every n, at most ℵ_n same-label dangerous predecessors
  with window ≤ ℵ_n (a *sparse* labelling). He can also apply this after any first reply (a static code), to the
  pairs that code leaves unseparated. So Row needs **(SL): no online η-labelling is sparse** (on the residual pairs of every code).
  (SL) mentions no replies. Opponent wins the label layer ⇒ Opponent wins 𝔖^0 ⇒ Opponent wins 𝔊_η (Corollary M.1).
- **Why Theorem D's method does not refute the sparse Opponent** (§3, SKETCH, heuristic). Every LABEL-type capture is
  *balanced*. Block n has ℵ_{n+1} stages, and the windows of its capture edges are certified only ≤ ℵ_{n+1} (upper
  bounds; true windows may be smaller, but nothing proves it). So at the top α, for every n, the captures with certified window ≤ ℵ_n number ≤ ℵ_n: exactly what a
  sparse labelling allows. By Corollary M.1 (PROVED) Row needs an **unbalanced configuration**: κ⁺ same-label targets of α whose windows are ≤ κ.
  This is the precise form of "one cardinal short" (REPLY Obs 3.6). It is already a **label-layer** statement.
- **χ(H′) > η in L[K][G_P]** for the H′ of REPLY Obs 3.7 (§4, PROVED relative to LABEL Theorem 4.4; blind referee:
  correct with cosmetic fixes). A *level jump* makes block-n captures have level ≥ n+2, so only adjacency at coordinates ≥ n+1 is needed, and SCP_ω
  supplies it. The same holds at every depth d. But the windows are then ≤ ℵ_{n+1} again: balanced. So FABLE9's
  decisive test comes out on Row's side for the label layer and gives nothing for replies. It neither refutes nor
  supports Conjecture (Opp).
- **FABLE9 refereed** (§6): A1, A2 and its corollary (row 0 fix), A3 (a)–(c), B1 and B2 hold as stated; A4's example
  holds, but its premise "survival needs countable fibres" is false. Three things do not hold: the "Equivalently" clause of (Opp); "a
  lower bound for χ(H′) would refute (Opp)"; and the generalisation "Obs 3.7's H′ is the deepest possible design"
  (the level jump refutes it). B3 is fair; the level jump realises its count.
- **Block coding** (§2.3; Lemma 2.3 PROVED, the rest SKETCH): replies on coordinates outside D_1 can code D_1-information. Against
  realisation rows this imposes *binary* closure conditions on the agreements A = agree(Φ_a, Φ_b). By a Kuratowski
  count, binary closures are not unary ones on any set of size ≥ ℵ_2. So (K_C) for all unary C (REPLY Remark 3.8,
  KC.md) is not obviously the whole static necessary condition. Lemma 2.3 compares closure families only, not chromatic
  numbers, so this is unproved. The natural static condition is FABLE9's (S) extended to all coordinates.

## 1. The per-step form

**Lemma 1.1 (one step) [PROVED].** Fix the history before step a, Row's z_a and a label k. Let
P_a(k) = {b < a : k_b = k, |J_ba| < η}. Opponent has a reply u_a with no match at a iff there is a choice
b ↦ j(b) ∈ J_ba on P_a(k) such that, for every coordinate j, the set {u_b(j) : j(b) = j} is not all of ω1.
*Proof.* (⇐) Let u_a(j) be a value outside that set, and 0 on unused j. Then u_a(j(b)) ≠ u_b(j(b)) with
j(b) ∈ J_ba. (⇒) Given u_a with no match, let j(b) be a point of J_ba where u_a and u_b differ. Then u_a(j) lies
outside {u_b(j) : j(b) = j}. ∎
- So a *countable-to-one* choice always works, whatever the earlier replies were. It is **not** necessary: only
  the image must miss a value (referee's counterexample: ℵ1 predecessors with J_ba = {j0} and u_b(j0) = 1 + index;
  u_a(j0) = 0 survives). (Lemma 3.1 of REPLY is the fixed-row version.)

## 2. What Opponent can do

### 2.1 Sparse labellings

**Definition.** An online labelling (k_a) is *sparse* on a family R of pairs if for every a and every n < ω,
|{b < a : (b, a) ∈ R, k_b = k_a, |J_ba| ≤ ℵ_n}| ≤ ℵ_n, and no same-label pair in R has an empty window.

**Theorem M (master criterion) [PROVED].** Suppose that at each step a Opponent can choose a label k_a < η and a
*first reply* υ_a: D_a → ω1. He may use the history and z_a, and in particular static codes are allowed. Let
R = {(b, a) : b < a, |J_ba| < η, υ_b↾J_ba = υ_a↾J_ba} be the pairs it leaves unseparated. If (k_a) is sparse on R,
Opponent wins 𝔊_η, and hence 𝔊^T_η and 𝔊^{T,W}_η.

*Proof.*
- At step a, split the same-label pairs of R into Q_0 = {b : |J_ba| ≤ ℵ0} and Q_n = {b : ℵ_{n−1} < |J_ba| ≤ ℵ_n} for
  n ≥ 1. Sparseness gives |Q_0| ≤ ℵ0 and |Q_n| ≤ ℵ_n.
- For b ∈ Q_0, let j(b) be any point of J_ba, which is nonempty. Let U_0 be the set of points used; it is countable.
- For n = 1, 2, … enumerate Q_n in type ≤ ω_n. Choose j(b) ∈ J_ba outside all points used so far. Fewer than ℵ_n
  have been used: U_0 is countable, the Q_m with m < n used ≤ ℵ_{n−1}, and Q_n so far < ℵ_n. And |J_ba| ≥ ℵ_n.
- Each coordinate j is chosen for countably many b ∈ Q_0 and at most one other b. Let d_a(j) ∈ ω1 avoid the
  countably many values d_b(j) with j(b) = j. Put u_a(j) = ⟨υ_a(j), d_a(j)⟩, using a pairing ω1 × ω1 → ω1.
- Let b < a have k_b = k_a and be dangerous. If (b, a) ∉ R, then υ differs somewhere on J_ba, so u does. If
  (b, a) ∈ R, then b lies in some Q_n (|J_ba| < η = ℵ_ω), and d differs at j(b) ∈ J_ba. So a has no match.
- Targets and window commitments only add ways for Row to lose, so the same strategy wins 𝔊^T_η and 𝔊^{T,W}_η. ∎

**Special cases [PROVED].**
- υ ≡ 0: **sparse labellings win** (the reply layer becomes a pure labelling problem).
- Row 0 gets a private label (D_0 = ∅, so J_{0a} = ∅); for a ≥ 1 the label is a proper η-colouring of N^C at z_a↾D_1, and υ_a(0, ξ) = code(z_a↾({0} × (C_ξ ∪ {ξ}))) (CH). Then R has no
  same-label pairs. This is p1175game 2.4 / REPLY Remark 3.8, and FABLE9 Lemma A1 with (S).
- FABLE9 Lemma A2 is the case υ ≡ 0, and conversely up to an online lev (referee's fix). If |J_ba| ≥ ℵ_{lev(b,a)} and
  |{b : lev(b, a) ≤ i}| ≤ ℵ_i, then a window ≤ ℵ_n forces lev ≤ n, so the labelling is sparse. Conversely a sparse
  labelling gives A2's hypothesis with lev(b, a) := the least n ≥ 1 with |J_ba| ≤ ℵ_n on same-label pairs, once windows
  ≤ ℵ0 are allowed countably often (Theorem M allows them). This lev is fixed only after k_a, and on the other pairs
  it must be padded (e.g. lev(b, a) := least i with e_a(b) < ω_i for an injection e_a: a → η).

**Corollary M.1 (what Row needs) [PROVED; the proof is a simulation, not a contrapositive].** If Row wins 𝔊_η (or 𝔊^T_η, or 𝔊^{T,W}_η), then Row wins the **sparse
label game** 𝔖^υ for every first-reply rule υ. In 𝔖^υ Row plays rows and Opponent plays labels only. Row wins if some
step a and some n have more than ℵ_n same-label pairs of R below a with window ≤ ℵ_n, or a same-label pair of R has
an empty window. (For 𝔊^T, count only targeted pairs; Theorem M has the same targeted version, same proof.)
- *Proof.* Let σ be Row's winning strategy in 𝔊_η, and let υ be a fixed rule evaluated on the history. In 𝔖^υ Row
  runs σ and computes Opponent's replies u_b = ⟨υ_b, d_b⟩ by the procedure of Theorem M, with a fixed well-order.
  This is defined as long as sparseness has held so far. σ wins, so a match occurs at some step a of the simulated
  game. By the proof of Theorem M that is impossible if sparseness holds at a, so sparseness fails at some step ≤ a,
  and Row wins 𝔖^υ. (The games have length λ and need not be determined, so "Opponent does not win" would not be
  enough; the simulation avoids that.) ∎
- (SL) := "Row wins 𝔖^0". It is a label-layer statement: it asks for a vertex with κ⁺ same-label neighbours whose
  agreement is ≤ κ, not just for one same-label neighbour with agreement < η (which is χ(N_η) > η).
- Opponent wins the label layer ⇒ Opponent wins 𝔖^0 ⇒ Opponent wins 𝔊_η. No implication back is known.

### 2.2 Labels that force large windows

- A label component z_a↾X, with X ⊆ D_1 and |X| = ℵ_m, forces X ⊆ J_ba for same-label pairs (LABEL 4.1 / REPLY 3.3).
  It costs ℵ_{m+1} labels. So with labels (m, z_a↾X_m, c) the sparse condition is needed only for n ≥ m, and among
  pairs of level > n (FABLE9's Corollary to A2). **Opponent's difficulty is exactly the high-level pairs with small
  windows**: a pair of lev > n with ℵ_m ≤ |J| ≤ ℵ_n. He cannot force large windows on them, since ω^{X} for |X| = η has
  λ values.
- Opponent's own ρ (from any □_{ℵ_ω}, or any injections e_a: a → η) bounds the low-level pairs: at most ℵ_n
  predecessors have lev ≤ n. So the whole problem sits on pairs that are high in Opponent's tree and low in window
  size. [PROVED, trivial.]

### 2.3 Block coding and binary closures

- The reply at a coordinate (c, ξ) with c ≥ 1 may code z_a↾({0} × S_{c,ξ}), S_{c,ξ} ∈ [η]^{≤ℵ0}. There are λ such
  coordinates, so λ countable sets can be coded, not only η as on D_1. [PROVED, immediate.]
- **Against the H-realisation rows [SKETCH].** z_a(c, ξ) = ⟨Φ_a(ψ_a c), Φ_a(ξ)⟩ and J_ba = J¹ × A, with
  J¹ \ Δ′ = ψ_b⁻¹[A] \ Δ′ (REPLY 2.2). So a same-label pair with 0 ∈ J¹ survives this code only if A is closed under the
  **binary** map T_b(ζ, ξ) = S_{ψ_b⁻¹(ζ), ξ}, for ζ ∈ A ∩ ψ_b[b \ Δ′] and ξ ∈ A. (If 0 ∉ J¹, the first coordinates
  differ at every (0, ξ′) and any nonempty S separates.) Opponent chooses S freely.
- **Lemma 2.3 (binary is not unary) [PROVED].** Let |X| ≥ ℵ_2 and let π: X × X → X be injective. There is no family of
  countable sets S_ξ (ξ ∈ X) with π(ζ, ξ) ∈ S_ζ ∪ S_ξ for all ζ, ξ. So no countable unary closure system C on X has all
  its closed sets π-closed.
  *Proof.* Take Z ⊆ X of size ℵ_1 and Y ⊆ X \ Z of size ℵ_2. For ζ ∈ Z the values π(ζ, ξ) (ξ ∈ Y) are distinct, and
  only countably many lie in S_ζ. So for each ζ ∈ Z, all but countably many ξ ∈ Y have π(ζ, ξ) ∈ S_ξ. Fewer than
  ℵ_2 ξ are exceptional for some ζ, so some ξ ∈ Y has π(ζ, ξ) ∈ S_ξ for all ζ ∈ Z. That is ℵ_1 distinct values in a
  countable set, a contradiction. For C: let cl(ξ) be the (countable) C-closure of {ξ}. Then cl(ζ) ∪ cl(ξ) is
  C-closed, since unary closure conditions are pointwise. If it were π-closed, π(ζ, ξ) ∈ cl(ζ) ∪ cl(ξ) for all ζ, ξ. ∎
- Meaning. KC.md's trace reduction K.1 and the finite-type theorem K.2 handle unary C only. The static condition Row
  must meet is (S) of FABLE9 with the reply allowed on **all** coordinates (υ_a: D_a → ω1 any function of z_a). That
  is Theorem M with R empty. Against realisation rows it includes binary closures, which no unary (K_C) covers. I did
  not decide whether a binary code defeats Theorem-B rows in L[K][G_P]. [HOPE for Opponent, no evidence either way.]

## 3. The test against Theorem D's rows: balance

**Lemma 3.1 (H is small off the cofinal part) [PROVED; this is SINGULAR Lemma 5.1(b), cf. p1175f Remark 4.3].** In L[K][G_P], let f ∈ ∏_{i≥1} ω_{i+1} and
V_f = {v : h_v(i) < f(i) for infinitely many i}. Then χ(H↾V_f) ≤ ℵ1. The same holds for every subgraph of H,
H′ included.
*Proof.* Let c_i be a proper colouring of G^{(i)}↾f(i) with countably many colours. Initial segments of G^{(i)} are
countably chromatic in L[K] (NOTK 7.3, LHR `lemma1`(1), used in LABEL 1.1), and the colouring persists (c_i depends
only on f(i)). Colour v ∈ V_f by
(I_v, ⟨c_i(h_v(i)) : i ∈ I_v⟩), where I_v = {i : h_v(i) < f(i)} is infinite. That is 2^{ℵ0} = ℵ1 colours. If u < v
is an H-edge with equal colours, then I_u = I_v is infinite, so it has some i ≥ lev(u, v). There h_u(i), h_v(i) < f(i)
are G^{(i)}-adjacent and get the same c_i-colour, a contradiction. ∎
- So all of χ(H) > η lives on vertices whose height vector eventually dominates any given f. That is where LABEL's
  top α sits: h_α(i) = χ(i), with min C_{χ(i)} > g(i). It also says what the sparse Opponent must handle: tops of
  cofinal height, as in scale arguments.

**Remark 3.1′ (Opponent can read the heights) [SKETCH: elementary, self-checked, added after the referee].** Against
the H-realisation rows, z_a(0, ξ) = ⟨Φ_a(ψ_a 0), Φ_a(ξ)⟩ shows all of Φ_a. In Theorem B (p1175f 4.2), R_j(a)(ζ) is odd
iff ζ ≤ ht_{j−1}(a), so h_a(i) = max{ζ : R_{i+1}(a)(ζ) odd} for every i ≥ 1. So height colourings (B2, Lemma 3.1) are
available to Opponent online. With η labels Opponent can handle ⋃_{ξ<η} V_{f_ξ}. That is no more than one V_g with
g ≥* all f_ξ, since tcf ∏ω_{i+1}/fin = λ. What is left is W_g = {v : h_v ≥* g} for a g fixed in advance, and
LABEL 4.4 works for every such g.

**Observation 3.2 (LABEL-type captures are balanced) [SKETCH, heuristic: it uses upper bounds on windows only].**
- In LABEL 4.4 a capture at stage ν ∈ B_n uses t_ζ with ζ ∈ B_n. By SCP_ω (c) it supplies adjacency only at
  coordinates i ∈ I_n = [n+1, ω). Coordinate n gets its top χ(n) at stage ω_n, before block n starts.
- With rows of depth d (adjacency demanded at j ≥ lev − d, Theorem-B windows ≤ ℵ_{lev−d}: REPLY 2.2 for d = 0,
  Obs 3.7 / FABLE9 B3 for d ≥ 1, SKETCH there), a block-n capture edge needs lev − d ≥ n+1. So its certified window is
  ℵ_{lev−d} ≥ ℵ_{n+1}, and §4 suggests that lev = n+d+1 is attainable (SKETCH there; lev can also be pushed higher,
  which only enlarges the certified window).
- Block n has ω_{n+1} stages. So at the top α, for every n, the captures whose certified window is ≤ ℵ_n come from
  blocks < n and number ≤ ℵ_n. **That is exactly the sparse bound of Theorem M.** The certified upper bounds alone
  cannot exhibit a violation of sparseness, with or without replies. The true windows may be smaller; Row would have
  to prove that.
- The same count explains REPLY Obs 3.6 and FABLE9 B1. B1 needs |T|⁺ · ℵ1 same-label predecessors with windows inside
  T ∪ {j}. That is an unbalanced configuration (κ⁺ predecessors, windows ≤ κ).

**Statement R (what Row's rows must satisfy) [PROVED as a necessary condition, by Corollary M.1].** For a reply-layer
win Row needs rows and, for every online η-labelling and every first reply υ, a vertex a and an n with **more than
ℵ_n** same-label υ-unseparated (targeted) predecessors b whose windows have size **≤ ℵ_n**. With Theorem-B-type rows
and LHR adjacency, the windows of block-n captures are certified only ≤ ℵ_{n+1}. So Row must bring the window of
ℵ_{n+1} block-n captures down to ℵ_n. Equivalently, Row must separate the ℵ_{n+1}-sized part of the rows (block
P_{n+1}) by something other than adjacency at coordinate n. Candidates: FABLE9 I3 (dual capture at coordinate n) and
I5 (Kurepa-type blocks). Both are HOPE.

## 4. χ(H′) > η: the level jump

H′ (REPLY Obs 3.7): u < v adjacent iff {h_u(j), h_v(j)} ∈ G^{(j)} for every j ≥ max(1, lev(u, v) − 1).

**Theorem 4.1 [PROVED relative to the proof of LABEL Theorem 4.4; the one changed step is checked in full].**
In L[K][G_P], χ(H′) > ℵ_ω. More generally, for each d < ω the graph H^{(d)} (adjacency at every j ≥ max(1, lev − d))
has χ > ℵ_ω.

*Proof.* Run the proof of LABEL 4.4 with two changes.
Notation: d is the depth; the new auxiliary top is called δ_ν.
- **Setup.** Before the staircase, extend p to p′ ≤ p containing nodes β_n (n < ω) with otp C_{β_n} = ω_{n+d}. A direct
  ladder construction does it: successor tops γ + ω with ladder {γ + k}, and at limits the ladder of the earlier tops
  (coherent by construction). Put ⟨β_n⟩ into x, and use p′ in place of p throughout (in x, in the staircase and in the
  U_n). Then β_n < γ_{p′} < α_0 < w_ν for all n and ν.
- **Colour task at stage ν ∈ B_n.** Choose r and x_ν exactly as in LABEL (w = w_ν <_{n+1} x_ν ≤ γ_r, r ⊩ ċ(x_ν) = k,
  h_{x_ν}↾I_n = t_ζ). Then replace "attach with ρ(x_ν, w_{ν+1}) = 0" by the following:
  - attach to x_ν (ALIGN F3): a top z* with ρ(x_ν, z*) = 0;
  - put C_{z*+j+1} = {z*+j}, δ_ν = z* + ω and C_{δ_ν} = C_{β_n} ∪ {β_n} ∪ {z*+j : j < ω};
  - put C_{δ_ν+j+1} = {δ_ν+j}, w_{ν+1} = δ_ν + ω and C_{w_{ν+1}} = {w_ν} ∪ {δ_ν + j : j < ω}.
  - This is a condition. C_{δ_ν} is club in δ_ν of type ω_{n+d} + 1 + ω. Its accumulation points below δ_ν are those
    of C_{β_n} and β_n itself, and C_{δ_ν} ∩ β_n = C_{β_n}. C_{w_{ν+1}} has type ω and no accumulation points.
  - p_{ν+1} ≤ r, so p_{ν+1} ⊩ ċ(x_ν) = k. It is ◁-definable from r, β_n and w_ν, so it lies in M′^{(n+1)}. The
    limit-stage definability argument of LABEL 4.4 now also uses ⟨β_n⟩ ∈ x.
- **Computation** (ρ as in SINGULAR 5.3: ρ(α, β) = max{tp(C_β ∩ α), ρ(α, min(C_β \ α)), ρ(ξ, α) : ξ ∈ C_β ∩ [η_{αβ}, α)}).
  - ρ(w_ν, w_{ν+1}) = 0, since min C_{w_{ν+1}} = w_ν. So (i) of LABEL 4.3 holds, and 4.3 (a)–(d), the heights h_α = χ
    and "α lies in every stable class" go through unchanged: for u < w_ν, ρ(u, w_{ν+1}) = ρ(u, w_ν). The only use
    of the old ρ(x_ν, w_{ν+1}) = 0 in LABEL 4.4 was to bound 4.3(i).
  - C_α ∩ x_ν = {w_{ν′} : ν′ ≤ ν} and min(C_α \ x_ν) = w_{ν+1}. So ρ(x_ν, α) ≥ ρ(x_ν, w_{ν+1}).
    min(C_{w_{ν+1}} \ x_ν) = δ_ν, so ρ(x_ν, w_{ν+1}) ≥ ρ(x_ν, δ_ν) ≥ tp(C_{δ_ν} ∩ x_ν) = ω_{n+d} + 1, because
    β_n < x_ν ≤ γ_r < z*.
    Hence ρ(x_ν, α) ≥ ω_{n+d} and lev(x_ν, α) ≥ n+d+1.
- **Edges.** Adjacency in H^{(d)} is demanded at the coordinates j ≥ lev(x_ν, α) − d ≥ n+1, all of which lie in I_n.
  There h_{x_ν}(j) = t_ζ(j) ∈ N^{(j)}_{χ(j)} = N^{(j)}_{h_α(j)} by SCP_ω (c). So {x_ν, α} ∈ H^{(d)}.
- The monochromatic-edge paragraph of LABEL 4.4 is unchanged. ∎
- *Level exactly n+d+1 [SKETCH].* ρ(x_ν, δ_ν) = max(ω_{n+d}+1, ρ(x_ν, z*) = 0, ρ(β_n, x_ν)). Also
  ρ(x_ν, w_{ν+1}) adds only ρ(w_ν, x_ν) < ω_{n+1}, and the walk from α adds ν+1 and ρ(w_{ν′}, x_ν) < ω_{n+1}. Choose
  the β_n with ρ(β_n, γ_{p′}) < ω_{n+d+1}. Then ρ(β_n, x_ν) < ω_{n+d+1} by LIT-ρ (b) along β_n, γ_{p′}, y*_0, α_0, w_0,
  w_ν, x_ν. So lev(x_ν, α) = n+d+1 and the certified window is ℵ_{(n+d+1)−d} = ℵ_{n+1}.
- **Consequences.** FABLE9 §5 step 2 comes out "χ(H′) > η", so the generalisation to (Opp) via a colouring of H′ has no
  first instance. But the windows of the new captures are ≤ ℵ_{n+1} on ℵ_{n+1} stages: balanced (§3). Depth buys
  nothing for replies. This is B3's own count (level-(m+1) colours matched by edges of level ≥ m+d+1); the level jump
  realises it.

## 5. What an Opponent proof would have to do

- In ZFC + GCH (+ □): win 𝔖^υ for one explicit first reply υ against *every* Row. By Corollary M.1 this is the only
  route through sparse labellings. (Lemma 1.1: replies need only miss a value per coordinate; countable-to-one is
  sufficient, not necessary.)
- In L[K][G_P] against the H-realisation rows: find an online labelling that is sparse on the pairs a binary block code
  leaves unseparated. By Lemma 3.1 only the vertices with dominating height vectors matter. By Observation 3.2 no
  capture of LABEL type can refute such a labelling. So an Opponent win there is **not excluded by anything known**.
  It would need an explicit labelling that handles high-level, small-window pairs at tops of cofinal height. I have
  none. [HOPE]
- Why no general proof can come from the tools here [SKETCH]. Every Opponent argument above is a countable-to-one
  choice (Lemma 1.1) fed by labels. An Opponent win from ZFC + GCH would need (SL) to fail in every such model. (SL) is
  a compactness-type statement one level above χ(N_η) > η (Theorem D), and Theorem D's own proof produces exactly
  balanced configurations. So deciding (SL) in L[K] is the real open problem. It is where the two sides meet.

## 6. Referee report on IDEAS-FABLE9 §§2–3 (requested by the coordinator)

- **Lemma A1: HOLDS.** The hypothesis "same-label pairs never have empty agreement" is redundant; it is implied by
  the existence of ξ ∈ agree(f, g). The consequence "χ(N^C) ≤ η ⇒ (S)" also holds: a non-C-closed agreement has some
  ξ with C_ξ ⊄ A, and the empty agreement is C-closed, so it is separated by the label.
- **Lemma A2: HOLDS.** The proof is REPLY 3.5's. It is equivalent to Theorem M with υ ≡ 0 (§2.1).
- **Corollary to A2: HOLDS**, with two fixes. Row 0 needs a private label, since J_{0a} = ∅. And "against fixed rows"
  means S_m and the c_m are computed from the whole row sequence.
- **Conjecture (Opp): the statement is a fair HOPE.** Two parts are unsupported. (1) "Equivalently, no graph on λ has
  rows with sub-level agreement and χ > η" is not proved. The quantifier over lev and partitions does not reduce to a
  single graph. (2) "A lower bound [for χ(H′)] would refute (Opp)" is false as stated. (Opp) lets Opponent choose lev
  and the label components z↾X_m, and Theorem 4.1 gives χ(H′) > η with windows ≤ ℵ_{n+1} on level-(n+2) edges, which
  is balanced and refutes nothing.
- **Lemma A3: HOLDS.** (a) Read u↾W as u↾(W ∩ D_b). (b) is correct. (c) is correct, and it is the static code
  υ_a(j) = z_a(j′_j) (a unary closure with C_j = {j′_j}) with empty residual.
- **Remark A4: the example HOLDS** (Fodor on the regressive choice j(ν) ∈ ν). **Its premise "survival needs a choice with
  countable fibres" is false** (referee, via Lemma 1.1): only the image of earlier replies on each fibre must miss a value.
- **Lemma B1: HOLDS**, trivially; its hypothesis is about the history of replies.
- **Lemma B2: HOLDS** as stated (a loopless G^{(m)} cannot have {h, h} as an edge). Its bullet is explicitly relative to
  "level-n colours matched by level-(n+1) edges", and there it is right. **The bold generalisation "Obs 3.7's H′ is the
  deepest possible design" FAILS:** the level jump of Theorem 4.1 gives block-n captures of level n+d+1, which need
  adjacency only at j ≥ n+1, for every d.
- **Proposition B3: fair.** It already says level-(m+1) colours are matched only by edges of level ≥ m+d+1, which is
  what the level jump realises, and its window count is the balance count of Observation 3.2. Theorem 4.1 adds that
  deeper graphs keep the label layer (χ(H^{(d)}) > η).
- FABLE9 §5: step 2 is decided (χ(H′) > η, Theorem 4.1), so step 3 ("if χ(H′) ≤ η") is a branch not taken and step 4
  applies. Its (PW_n) check is not done here.

## 7. Referee record

**Blind referee, 1 Jan 2027, ~12:22–12:28 CET (Claude Opus 5.5, read-only, no web, no code; given only the file
paths and the items).** Verdicts, with the fixes now applied above:
- Lemma 1.1: CORRECT. The side bullet "countable-to-one is also necessary" was WRONG (counterexample quoted in §1);
  deleted, and the same overclaim was fixed in §5 and §6 (A4).
- Theorem M: CORRECT. Special cases: CORRECT WITH FIXES (row 0 private label; A2 "equivalence" only with an online,
  padded lev). Corollary M.1: the first version argued by contrapositive, which fails because a game of length λ need
  not be determined. Replaced by the referee's simulation proof. The targeted version is stated.
- Lemma 2.3: CORRECT. Caveat accepted: it compares closure families, not chromatic numbers, so §0's "(K_C) for all
  unary C is not the whole static condition" is downgraded to "not obviously"; the claim that Opponent's block codes
  realise an injective π is a SKETCH.
- Lemma 3.1: CORRECT. It is SINGULAR Lemma 5.1(b) (and p1175f Remark 4.3), now cited; not new.
- Theorem 4.1: CORRECT WITH cosmetic FIXES (notation clash d; use p′ in x and in the U_n). The referee checked the
  condition, the ρ-walk, that nothing else in LABEL 4.4 used ρ(x_ν, w_{ν+1}) = 0, the β_n, membership in M′^{(n+1)},
  and I_n. Note: lev can be pushed arbitrarily high, so "level exactly n+d+1" stays SKETCH and Observation 3.2 is
  heuristic (upper bounds only); both are now labelled so.
- §6: mostly fair. A4 was too lenient (fixed). B2's "FAILS" applies only to the bold generalisation (reworded). B3's
  "mechanism is different" was unfair (withdrawn). "First failing step" was a branch not taken (reworded).
