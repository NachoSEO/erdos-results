# Erdős Problem #1175, fifth follow-up: a conditional route from the row game to a killer of η⁺, and a one-way reduction of the reply layer to a label game

**Author:** Nacho Mascort (with Claude, Anthropic).

**Claim: partial. This does NOT settle #1175.** No cardinal is shown to be, or not to be, a witness for κ = ℵ1, in
ZFC or in any model. The main result is conditional (Theorem 8.1): if Row has a winning strategy in a strengthened
form 𝔊^{T,W}_η of the row game of [D, §7.4], in a model of GCH with η singular of countable cofinality, then a forcing
extension with the same cardinals and GCH has a killer of η⁺. This proves, for the strengthened game, the reduction
that [D, §7.4] stated only as a SKETCH. That Row has such a strategy is not known to hold in any model; it fails
wherever (K) holds at η, and it is open in the models L[K] and L[K][G] of [F]. We also show that Opponent can always
handle the replies once his labels are *sparse* (Theorem M), so that a Row win needs a Row win in a game with labels
only, the sparse label game 𝔖^υ, for every first-reply rule υ (Corollary M.1): a necessary condition; the converse is
not known. Finally, in the model of [F] the graphs H′_d keep chromatic number > ℵ_ω at every depth d (Theorem 10.1).

This note follows our submissions uepndq (shift graphs; DOI
[10.5281/zenodo.25843110](https://doi.org/10.5281/zenodo.25843110)) and its follow-ups
[[D]](https://github.com/NachoSEO/erdos-results/tree/main/p1175d) (EPAD zkbsha),
[[E]](https://github.com/NachoSEO/erdos-results/tree/main/p1175e) (EPAD 92uv72) and
[[F]](https://github.com/NachoSEO/erdos-results/tree/main/p1175f) (EPAD dzzqeq: the consistency of ¬(K), and
χ(N_{ℵ_ω}) = ℵ_{ω+1} in a model L[K]). Their results are cited by number, for example [F, Theorem 9.6]. §§3–7
re-prove, at a singular width, §§1 and 3–5 of elcontemplador's research draft [Elc26]
(github.com/elcontemplador/erdos-1175-chromatic-gaps, commit 79693fd); §7 lists exactly what is taken from it and
what is new.

Every result is labelled **PROVED**, **PROVED modulo X** (X a cited result, stated where it is used) or **SKETCH**.
SKETCH items are stated only in the open questions (§11), with pointers to them elsewhere. "Refereed" means checked by
at least one blind AI referee; §13 lists them. The proof of Theorem 8.1 uses no cited input beyond standard forcing
facts and [D, Fact 3.1(a)]. **No human has checked any of this.**

## 1. Summary

### 1.1 The main results

**Theorem 8.1 (the game reduction). PROVED; refereed twice (agent referees G1, G2).** Let V ⊨ ZFC + GCH, let η be a
singular cardinal of cofinality ω (so η is a strong limit), and λ = η⁺. Suppose that in V Row has a winning strategy
in the game 𝔊^{T,W}_η of Definition 2.1(c). Then there is a forcing P_Λ ∈ V (< λ-strategically closed, λ⁺-Knaster,
of size ≤ λ⁺) such that, for F P_Λ-generic over V, in V[F]:
- cardinals, cofinalities and GCH are those of V;
- there is a triangle-free graph G on λ with χ(G) = λ;
- every subgraph of G with χ ≤ ℵ1 is countably chromatic, and so is every subgraph on ≤ η vertices.

So G has no subgraph at all of chromatic number exactly ℵ1: it is a killer of η⁺, and η⁺ is not a witness for ℵ1 in
V[F]. For η = ℵ_ω (Corollary 8.5, PROVED modulo [F]): if ZFC + V = L proves that some condition of [F]'s two-step
forcing over L forces a Row strategy in 𝔊^{T,W}_{ℵ_ω} in the model L[K][G] of [F], then Con(ZFC) ⇒ Con(ZFC + GCH +
"ℵ_{ω+1} is not a witness for ℵ1").

**Theorem M (Opponent's criterion; η = ℵ_ω). PROVED; refereed once (O1).** If Opponent chooses labels online, and
first replies υ_a: D_a → ω1, so that in every play the labels are *sparse* on the dangerous pairs that the first
replies leave unseparated (for every a and n, at most ℵ_n same-label such pairs (b, a) have a window of size ≤ ℵ_n,
and none has an empty window), then Opponent wins 𝔊_η, 𝔊^T_η and 𝔊^{T,W}_η.

**Corollary M.1 (what Row needs). PROVED; refereed once (O1; the proof is the referee's).** If Row wins 𝔊_η (or
𝔊^T_η, or 𝔊^{T,W}_η), then Row wins the sparse label game 𝔖^υ (Definition 2.3) for every first-reply rule υ. 𝔖^υ has
no replies: Row plays rows, Opponent plays labels, and Row wins when sparseness fails. This is a necessary condition
for Row only; the converse is not known ((Q23)).

**Theorem 10.1 (the label layer at every depth). PROVED modulo LIT-ρ of [F, §3], relative to the proof of
[F, Theorem 9.6]; refereed once (O1).** In the model L[K][G] of [F], for every d < ω the graph H′_d, in which
u < v are adjacent iff {h_u(j), h_v(j)} ∈ G^{(j)} for every j ≥ max(1, lev(u, v) − d), has χ(H′_d) > ℵ_ω. (H′_0 is
[F]'s H^{(ω)}, and the case d = 0 is [F, Theorem 9.6]. The H′_d are not the graphs H^{(m)} of [F, Definition 7.0].)

Around them: Proposition 8.3 and Remark 8.4 (the natural candidate rows in L[K][G]), Lemma 9.1 (one step of replies)
and Lemma 9.2 (binary closure conditions are not unary).

### 1.2 Why it matters for #1175

Formal Conjectures, `FormalConjectures/ErdosProblems/1175.lean`, main statement, tagged `research open`:

```lean
theorem erdos_1175 :
    ∀ (κ : Cardinal), ℵ₀ < κ →
      ∃ (μ : Cardinal),
        ∀ (V : Type*) (G : SimpleGraph V), G.chromaticCardinal = μ →
          ∃ (H : G.Subgraph), H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ
```

In words (Erdős–Hajnal, [Bu99, item 7.92]): for every uncountable κ, is there μ such that every graph of chromatic
number μ has a triangle-free (not necessarily induced) subgraph of chromatic number κ? Such μ is a *witness* for κ. A
*killer* of μ is a graph of chromatic number μ with no triangle-free subgraph of chromatic number exactly ℵ1; μ is a
witness for ℵ1 iff it has no killer [D, §3]. At κ = ℵ1 the open case is η⁺ for η a singular strong limit, for example
ℵ_{ω+1} under GCH ([D, §9], [E, §9]).
- **The mechanism.** In [Elc26], the lower bound χ = θ⁺ at a regular width θ is a recursion in the ground model: from
  a condition forcing a colouring h: θ⁺ → θ, each step reads off a label (the colour of a new top) and replies (values
  of scheduled maps at that top) and avoids matches, and a prepared matrix gives the contradiction. [D, §7.4] modelled
  this at a singular width η as the row game 𝔊_η, and stated "a Row strategy gives a killer of η⁺" as a SKETCH with
  four unchecked inputs: the local colouring facts at cofinality ω; fusion and realising the answers with supports of
  size η; scheduling without ♦; and [Elc26]'s Theorem B itself. By [D, Cor 7.2], [Elc26]'s gap property is impossible
  at a singular width, so only subgraphs of chromatic number ≤ ℵ1 can be controlled.
- **What Theorem 8.1 does.** It proves the link, with all four inputs, for 𝔊^{T,W}_η, where Row also names targets T_a
  and commits to ≤ η windows 𝒲_a. For 𝔊_η itself one input fails: the classification at a step must handle every
  request (k, J, w) with J small, and there are η^ω = λ of them (Lemma 5.2); the commitments bring this down to η. The
  hypothesis is stronger than that of [D, §7.4] (Remark 2.2), but it is now the only missing piece for a killer of η⁺
  by this route.
- **What Theorem M does.** [F] removed the label-layer block in L[K] (χ(N_{ℵ_ω}) = ℵ_{ω+1}, so Row wins the label
  layer, [F, Cor 9.8]); the reply layer ([F, (Q19)]) remained. Theorem M shows that a sparse labelling always handles
  the replies, and Corollary M.1 gives a necessary condition for Row that involves labels only: a Row win in 𝔊_η
  requires a Row win in the label game 𝔖^υ for every υ; the converse is not known. The weakest form, (SL) of
  Definition 2.3, asks for a vertex with more than ℵ_n same-label dangerous predecessors whose windows have size ≤ ℵ_n,
  or with a same-label dangerous predecessor with an empty window; it lies one level above χ(N_η) > η, which asks for
  one same-label dangerous predecessor.
- **What Theorem 10.1 does.** Deeper graphs were proposed to make windows small relative to levels ((Q22)). The label
  layer survives at every depth in [F]'s model; whether depth helps with (SL) is open.
- **The natural candidate.** In L[K][G], the rows of [F, Theorem 4.2] for H′_0, with targets along H′_0 and
  windows read off ρ, never make a faulty move and beat every Opponent with replies constant within rows
  (Proposition 8.3, Remark 8.4). Whether they beat every Opponent is the hypothesis of Theorem 8.1 for this strategy.

### 1.3 What it does not do

- **It does not solve #1175.** No killer of any η⁺ is built in any model, and no cardinal is shown to be, or not to
  be, a witness.
- **The hypothesis of Theorem 8.1 is not known to hold in any model; it fails wherever (K) holds at η.** No Row
  strategy in 𝔊^{T,W}_η, or even in 𝔖^0, is known anywhere. It is open in L[K] and L[K][G]: no Opponent strategy is
  known there, nor from ZFC + GCH + □_η.
- **Where (K) holds at η**, Opponent wins 𝔊_η with labels alone [D, Thm 8.6], hence all three games; the same holds
  whenever χ(N_η) ≤ η [E, Cor 8.3(b)]. This happens at limits of ω measurable cardinals, at ℵ_ω in the Eskew–Hayut
  model [D, Cor 8.7.1], in the Ben-David–Magidor model granted the property Shelah states (conditional in
  [D, Cor 8.8.1(b)]), and above an ω1-strongly compact cardinal [E, Prop 8.4]. So Theorem 8.1 is of use only in
  L-like models, such as L[K] and L[K][G] of [F].
- **One cardinal, one cofinality.** Theorem 8.1 gives one failing successor η⁺, with cf η = ω. A refutation of #1175
  at κ = ℵ1 needs, in one model, killers at η⁺ for every singular strong limit η of every cofinality, and at all the
  other successors ([E, §9], [D, (Q7), (Q8)]). Other cofinalities are not treated ((Q26), a SKETCH).
- **Theorem M and Corollary M.1 are one-way.** A Row win in every 𝔖^υ is necessary for a Row win in 𝔊_η; it is not
  known to be sufficient. **Theorem 10.1** concerns the label layer only.
- The model of Theorem 8.1 is a forcing extension of V, not elcontemplador's model M; combining the two constructions
  was not studied.

### 1.4 How the proof of Theorem 8.1 goes

The graph order Q_η (§§2.4, 3) is the η-form of [Elc26, §1]: tops of cofinality ω carry ladders of order type η, and
a new legality rule (L3′) keeps tops out of the clubs of marks. One local step of [Elc26, §1] fails at ladder type η
(Remark 3.2) and is replaced by checking omission of odd colours on every new test (Theorem 3.4). The column forcing
P_Λ (§4) gives every g: λ → ω1 a countable column, with supports of size ≤ η. For the lower bound (§§5–7), a recursion
of length λ in V plays 𝔊^{T,W}_η against Row's strategy: at each step ≤ η requests are classified (§5, using the
commitments), and a trial builds a new top whose ladder is scheduled in ω phases of length < η (§6). Opponent's move
is read off from that top and never gives a targeted match, so Opponent wins the play (Theorem 7.1): a contradiction.

## 2. Definitions and notation

### 2.1 Setting

- Throughout §§2–8, V ⊨ ZFC + GCH, η is a singular cardinal with cf η = ω (so η is a strong limit), λ = η⁺ and
  Λ = λ⁺. Fix regular uncountable cardinals μ_0 < μ_1 < ⋯ cofinal in η (for η = ℵ_ω take μ_n = ℵ_{n+1}).
- GCH facts used: (G1) λ^η = λ^{<λ} = λ and Λ^λ = Λ; (G2) 2^ν < η for ν < η; (G3) ω1^ν = 2^ν = ν⁺ for
  ℵ1 ≤ ν < η; (G4) 2^ρ = ρ⁺ for every infinite ρ.
- E* = {4, 6, 8, …}, and τ(n) = 2n + 4 maps ω bijectively onto E*.
- D_a = a × η (a < λ) is the set of *coordinates* before step a; D_0 = ∅ and D_b ⊆ D_a for b ≤ a. *Small* means of
  size < η.
- Graphs are simple, and "subgraph" means a not necessarily induced subgraph. For g: V(G) → X, a *countable column*
  of g is a map f: V(G) → ω such that f(u) = f(v) implies g(u) = g(v) on every edge uv. **Fact 2.0** [D, Fact
  3.1(a)]: if Y is a subgraph of G with χ(Y) ≤ ν, every extension g: V(G) → ν of a proper ν-colouring of Y differs on
  every edge of Y. So if every g: V(G) → ω1 has a countable column, every subgraph of G with χ ≤ ℵ1 is countably
  chromatic.
- A(μ, ν) is the graph on ω^μ in which f ~ g iff f ≠ g and |agree(f, g)| < ν, and N_η = ⋃_{ν<η} A(η, ν). (K) at η
  is sup_{ν<η} χ(A(η, ν)) < η, equivalently χ(N_η) < η [D, Thm 8.6].
- Clashes, resolved by section: h (a colouring name, §§5–8) and h_v (height vectors, §10, as in [F]); G (our graph,
  §§4–8) and G^{(i)}, L[K][G] (as in [F]); P_α, P_Λ (§4) and P ([F]'s forcing adding □_{ℵ_ω}); Φ_n (phases, §6) and
  Φ ([F, Theorem 4.2], §8); B, B_n (§6) and the blocks B_n of §10. [Elc26]'s Theorem B is not [F, Theorem 4.2]. Our
  graphs H′_d (Definition 10.0) are not [F]'s H^{(m)} of [F, Definition 7.0]; H′_0 is [F]'s H^{(ω)}.

### 2.2 The row games

**Definition 2.1.** Each game has λ steps, one for each a < λ.
- (a) **𝔊_η** [D, §7.4]. At step a, Row plays a row z_a: D_a → ω; then Opponent plays a label k_a < η and a reply
  u_a: D_a → ω1. For b < a the *window* is J_ba = {j ∈ D_b : z_b(j) = z_a(j)}. The pair (b, a) is *dangerous* if
  |J_ba| < η, and a *match* if it is dangerous, k_b = k_a and u_b↾J_ba = u_a↾J_ba. Row wins a play iff a match occurs.
- (b) **𝔊^T_η.** Row's move at a is (z_a, T_a) with T_a ⊆ a (the *targets*); (b, a) is *targeted* if b ∈ T_a. Row
  wins iff a targeted match occurs.
- (c) **𝔊^{T,W}_η.** Row's move at a is (z_a, T_a, 𝒲_a), where 𝒲_a ⊆ [D_a]^{<η} and |𝒲_a| ≤ η (the *window
  commitments*). Row's move at a is *faulty* if some targeted dangerous pair (b, a) has J_ba ⊄ W for every W ∈ 𝒲_b.
  The play stops at the first step a at which either Row's move is faulty (Opponent wins), or Row's move is not
  faulty and some targeted pair (b, a) is a match (Row wins). If neither ever happens, Opponent wins.

**Remark 2.2.**
- A winning strategy for Row in 𝔊^{T,W}_η gives one in 𝔊^T_η (forget the 𝒲_a), and one in 𝔊^T_η gives one in 𝔊_η
  (forget the T_a), since a targeted match is a match. So 𝔊^{T,W}_η is the hardest of the three for Row.
- *Row 0* (referee point G2-M4). D_0 = ∅, so J_{0a} = ∅, and (0, a) is dangerous whenever 0 ∈ T_a. Row must then
  have put some W, for example ∅, into 𝒲_0, or the move is faulty. This is harmless.
- *The label layer.* Opponent *wins with labels alone* if some labelling strategy wins whatever replies he plays. If
  (K) holds at η, Opponent wins 𝔊_η with labels alone [D, Thm 8.6]. Under CI_η (which follows from □_η, [E, Lemma
  8.2]) and GCH, Opponent wins 𝔊_η with labels alone iff χ(N_η) ≤ η [E, Cor 8.3]. In [F]'s model L[K],
  χ(N_{ℵ_ω}) = ℵ_{ω+1}, so Row wins the label layer there [F, Thm 9.7, Cor 9.8].

### 2.3 Sparse labellings and the label game (η = ℵ_ω)

**Definition 2.3.** Let η = ℵ_ω.
- A *first-reply rule* υ assigns to every sequence of rows (z_b : b ≤ a) and labels (k_b : b ≤ a) a map
  υ_a: D_a → ω1. In a play, R^υ is the set of pairs (b, a), b < a, with |J_ba| < η and υ_b↾J_ba = υ_a↾J_ba: the
  dangerous pairs that the first replies leave *unseparated*.
- A labelling (k_a) is *sparse at a* on a set R of pairs if (i) for every n < ω, at most ℵ_n pairs (b, a) ∈ R with
  k_b = k_a have |J_ba| ≤ ℵ_n, and (ii) no pair (b, a) ∈ R with k_b = k_a has J_ba = ∅. It is *sparse* on R if it
  is sparse at every a.
- **The sparse label game 𝔖^υ.** It has λ steps. At step a Row plays z_a: D_a → ω and then Opponent plays k_a < η.
  Row wins iff at some step a the labelling is not sparse at a on R^υ. In the *targeted* form Row also plays T_a ⊆ a,
  and only targeted pairs count.
- **(SL)** is the statement "Row has a winning strategy in 𝔖^0", where υ ≡ 0, so that R^0 is the set of all
  dangerous pairs.

Immediate facts. R^υ ⊆ R^0, so a Row win in some 𝔖^υ gives (SL). If Opponent wins 𝔊_η with labels alone, his labels
leave no same-label dangerous pair (otherwise constant replies would give a match), so they are sparse on every R^υ.
Hence (SL) implies χ(N_η) > η, by [E, Cor 8.3(b)].

### 2.4 The graph order Q_η (the η-form of [Elc26, §1])

**Definition 2.4.** A condition q has a length ℓ_q < λ, which is 0 or a successor ordinal, and assigns to each
y < ℓ_q one type:
- *top*: cf y = ω, with a label p(y) and a ladder L_y ⊆ y, strictly increasing and cofinal in y, of order type η,
  with p(y) < min L_y;
- *record*: y is a limit ordinal, with x_y ⊆ y strictly increasing and cofinal in y, of order type a limit ordinal
  < η;
- *mark*: y is a limit of uncountable cofinality;
- *blank*: y is not a limit of uncountable cofinality.

So every limit of uncountable cofinality is a record or a mark. The *tests* of q are the sets L_y and x_y. q is
*legal* if:
- (L1) if t is a top, U a test, t ∈ U and U ∩ t ≠ ∅, then p(t) > sup(U ∩ t);
- (L2) if U is a test and β is a limit point of U with 0 < β < sup U, then β is a record and x_β = U ∩ β;
- (L3′) every mark y carries a club C ⊆ y containing no record and **no top**.

Q_η is the set of legal conditions, and q′ ≤ q iff q′ end-extends q (ℓ_{q′} ≥ ℓ_q, with the same data below ℓ_q). The
graph G_q has vertex set ℓ_q and edges {t, y} for y a top and t ∈ L_y. "New" and "old" always refer to ℓ_q.

*Differences from [Elc26, §1].* There, at a regular width θ, tops have cofinality θ and ladders order type θ. Here
tops have cofinality ω (there are no points of cofinality η), records of any limit type < η sit at any limit, and
(L3′) adds "no top". At a regular θ the added clause is automatic (the limit points of a continuous sequence of length
cf y ≤ θ have cofinality < θ, so they are not tops); at η it is not, because tops have cofinality ω.

### 2.5 The column forcing P_Λ (the η-form of [Elc26, §3])

A *table* for q ∈ Q_η is a map f: ℓ → ω with ℓ ≤ ℓ_q. It is *good* if for every test U of q, f[U ∩ ℓ] omits
infinitely many odd numbers. (This is [Elc26, §1]'s notion, required on **all** tests.)

**Definition 2.5.** By recursion on α ≤ Λ we define P_α, together with names g_ξ (ξ < Λ) fixed by the bookkeeping of
Lemma 4.6, g_ξ a P_ξ-name for a map λ → ω1. A condition r ∈ P_α is a triple (q_r, I_r, (f^r_ξ)_{ξ∈I_r}) with
q_r ∈ Q_η, I_r ∈ [α]^{≤η} (the *support*) and each f^r_ξ: ℓ_{q_r} → ω good for q_r (the *columns*), such that for
each ξ ∈ I_r, r↾ξ := (q_r, I_r ∩ ξ, (f^r_ζ)_{ζ∈I_r∩ξ}) lies in P_ξ and forces

  (C_ξ) for every top y < ℓ_{q_r} and every t ∈ L_y: f^r_ξ(t) = f^r_ξ(y) ⇒ g_ξ(t) = g_ξ(y).

r′ ≤ r iff q_{r′} ≤ q_r, I_{r′} ⊇ I_r and f^{r′}_ξ ⊇ f^r_ξ for ξ ∈ I_r. So P_α ⊆ P_β for α ≤ β, and P_0 = Q_η.
This is [Elc26, §3] with supports of size ≤ η and maps into ω1 only.

## 3. The graph order and the local colouring facts

A table f is *proper* on an edge if the two endpoints get different values.

**Fact 3.1. PROVED; refereed twice.**
- (a) Every test is independent, and G_q is triangle-free.
- (b) (*Uniqueness.*) Let β be a limit and U a test with U ∩ β cofinal in β. If β = sup U, then U is the ladder or
  record at β. If β < sup U, then β is a record and U ∩ β = x_β. Hence no test is cofinal in a mark or a blank; if β is
  a top, the only test cofinal in β is L_β; if β is a record, every test cofinal in β meets β in x_β.
- (c) (*Appending.*) For q ∈ Q_η and δ < λ there is q′ ≤ q with ℓ_{q′} > δ, and there is q′ ≤ q with a top y′ such
  that p(y′) ≥ max(δ, ℓ_q), so that L_{y′} ∩ ℓ_q = ∅.

*Proof.* (a) If s < t lie in a test U and {s, t} is an edge, then t is a top and s ∈ L_t, so s > p(t) > sup(U ∩ t) ≥ s
by (L1). A triangle x < w < y has y a top with x, w ∈ L_y (only tops have earlier neighbours, namely their ladder), and
{x, w} would be an edge inside the test L_y.
(b) Tests at a point y are cofinal in y, so β = sup U forces U to be the test at β. If β < sup U, apply (L2). A top is
not a record, so at a top only the first case occurs.
(c) Let b = max(ℓ_q, δ + 1) and define q′ of length b + η + 1. Points in [ℓ_q, b] are marks if they are limits of
uncountable cofinality, and blanks otherwise. Points b + i + 1 (i < η) are blanks. Points b + i with i < η a nonzero
limit are records with x_{b+i} = {b + i′ + 1 : i′ < i} (of limit type i < η). The point b + η is a top with p = b and
L = {b + i + 1 : i < η} (type η, cofinal, cf(b + η) = ω, p < min L). (L1): the new tests consist of blanks. (L2): the
limit points of {b + i′ + 1 : i′ < i} below its supremum are the b + i″ (i″ < i a limit), which carry the right
records. (L3′): a mark y in (ℓ_q, b] uses the club (ℓ_q, y), which contains only blanks and marks. For the first claim
stop at length b + 1. ∎

**Remark 3.2 (one step of [Elc26, §1] at ladder type η). PROVED; refereed twice.** At a ladder of regular uncountable
order type θ, [Elc26, §1] uses that the colour set of a whole ladder is already attained on a proper accumulation
prefix, and deduces that on a successor segment goodness need only be checked on the records inside it. At regular θ
this is true (a countable set of first occurrences on a ladder of regular uncountable type is bounded). At ladder
type η both statements are false: give the μ_m-th point of L_y the value 2m + 1 and every other point an even value;
every record x_β ⊆ L_y, a proper prefix of type < η, contains only finitely many μ_m-th points, yet the ladder uses
every odd number. This is not an error in [Elc26], whose ladders have regular type. The η-construction never uses the
statement: goodness is checked on all tests (Theorem 3.4(d)).

**Lemma 3.3 (the extension step). PROVED; refereed twice.** Let α ≤ γ ≤ β ≤ ℓ_q. Let f: [α, γ) → ω be such that
f[L_t ∩ [α, γ)] omits infinitely many odd numbers for every top t ∈ [γ, β). Let c: [γ, β) → ω be proper on the edges
inside [γ, β), with finite image on every test. Optionally let y* ∈ [γ, β) have no neighbour in [α, γ), and let
n* ∈ ω. Then there is f′ ⊇ f on [α, β) with f′(y*) = n*, proper on every edge inside [α, β) with an endpoint in
[γ, β), and with |f′[U ∩ [γ, β)]| ≤ |c[U ∩ [γ, β)]| + 2 for every test U.

*Proof.* Call v ∈ [γ, β) *exceptional* if it has a neighbour in [α, γ); then v is a top with L_v ∩ [α, γ) ≠ ∅, and
v ≠ y*.
- *A test U contains at most one exceptional vertex.* If v < v′ are exceptional and in U, then v ∈ U ∩ v′, so
  p(v′) > sup(U ∩ v′) ≥ v ≥ γ by (L1), and L_{v′} ⊆ (p(v′), v′) misses [α, γ). Contradiction.
- *Definition.* Let ι be an injection of ω into the even numbers other than n*. Put f′(y*) = n*, and f′(v) = ι(c(v))
  for the other non-exceptional v ∈ [γ, β). Then, in increasing order, give each exceptional v an odd value that is
  not in f[L_v ∩ [α, γ)], is ≠ n*, and is ≠ f′(w) for the at most one exceptional w ∈ L_v. Such a value exists by the
  hypothesis on f.
- *Properness.* Let {w, v} be an edge, w < v, v ∈ [γ, β); so v is a top and w ∈ L_v. If w < γ, then v is exceptional
  and f′(v) ∉ f[L_v ∩ [α, γ)] ∋ f(w). If w ≥ γ: two non-exceptional vertices other than y* get ι∘c, which is proper;
  y* against a non-exceptional vertex is n* against ι[ω] ∌ n*; an exceptional vertex against a non-exceptional one is
  odd and ≠ n* against even or n*; of two exceptional vertices, the later one v avoided f′(w).
- *Image.* f′[U ∩ [γ, β)] ⊆ ι[c[U ∩ [γ, β)]] ∪ {n*} ∪ {the value of the ≤ 1 exceptional vertex of U}. ∎

**Theorem 3.4 (local colouring facts at cofinality ω). PROVED; refereed twice.** Let q ∈ Q_η.
- (a) (LF1.) For α ≤ β ≤ ℓ_q there is c: [α, β) → ω, proper on every edge of G_q inside [α, β), with c[U ∩ [α, β)]
  finite for every test U.
- (b) (LF2.) Let ℓ ≤ ℓ′ ≤ ℓ_q, let f: ℓ → ω be good (not necessarily proper), and optionally let y* ∈ [ℓ, ℓ′) have no
  neighbour below ℓ and let n* ∈ ω. Then there is f′ ⊇ f on ℓ′ with f′(y*) = n*, proper on every edge with an endpoint
  in [ℓ, ℓ′), and with f′[U ∩ [ℓ, ℓ′)] finite for every test U; in particular f′ is good. f′ can be chosen by a fixed
  function of (q, ℓ′, f, y*, n*).
- (c) (LF3′, persistence.) Let q′ ≤ q and ℓ ≤ ℓ_q. For every test U′ of q′ that is not a test of q, U′ ∩ ℓ is finite
  or equals x_β ∪ F with x_β a record of q and F finite. Hence a table f: ℓ → ω is good for q iff it is good for q′.
- (d) Goodness is checked on **all** tests, records and ladders. Wherever the construction creates a test, omission is
  checked on it directly: tests inside an extension interval by (b); the records and the ladder built by the trial by
  Claim 6.6; the fusion rule creates no tests (Lemma 4.3).

*Proof of (a).* By induction on β ≤ ℓ_q, for all α ≤ β at once. Write c_{α,β} for the colouring found. The case
α = β is trivial.
- *β = β′ + 1.* Apply Lemma 3.3 with γ = β′, f = c_{α,β′} (finite image on every test, so the hypothesis holds) and
  c ≡ 0 on {β′}.
- *β a limit that is a blank or a mark.* By Fact 3.1(b) no test is cofinal in β. Choose a strictly increasing
  continuous sequence (α_ν : ν < cf β) cofinal in β with α_0 = α such that no α_ν with ν a limit is a record or a top:
  if cf β = ω, any ω-sequence (there are no limit ν); if cf β > ω, β is a mark, and for ν ≥ 1 let α_ν enumerate a
  closed cofinal subset of type cf β of the club of (L3′) above α. Build c_ν on [α, α_ν): c_0 = ∅; c_{ν+1} from Lemma
  3.3 with f = c_ν, γ = α_ν and c = c_{α_ν, α_{ν+1}} (induction hypothesis, α_{ν+1} < β); unions at limits. By
  induction every c_ν is proper on the edges inside [α, α_ν) and has finite image on every test: at a successor by
  Lemma 3.3; at a limit ν because every edge lies below some α_{ν′}, and because no test is cofinal in α_ν (a blank or
  a mark, Fact 3.1(b)), so every U ∩ [α, α_ν) lies in some [α, α_{ν′}). The same argument at β gives c_{α,β}.
- *β a top or a record.* Let Z = L_β or x_β, Z = {t_ν : ν < ϱ} increasing (ϱ = η or a limit < η). Let ν_0 be least
  with t_{ν_0} ≥ α; put σ_{ν_0} = α and σ_ν = sup_{ν′<ν}(t_{ν′} + 1) for ν_0 < ν ≤ ϱ, so σ_ϱ = β and the intervals
  [σ_ν, t_ν + 1) partition [α, β). *For ν > ν_0, t_ν has no neighbour in [α, σ_ν)*: if t_ν is a top, Z ∩ t_ν ≠ ∅, so
  p(t_ν) > sup(Z ∩ t_ν) = sup_{ν′<ν} t_{ν′} by (L1), hence L_{t_ν} ⊆ [σ_ν, t_ν). Build c_ν on [α, σ_ν)
  (ν_0 ≤ ν ≤ ϱ), proper inside, with finite image on every test and c_ν(t_{ν′}) = 0 for ν_0 ≤ ν′ < ν: c_{ν_0} = ∅;
  c_{ν+1} from Lemma 3.3 with f = c_ν, γ = σ_ν, c = c_{σ_ν, t_ν+1} (induction hypothesis), y* = t_ν and n* = 0; unions
  at limits. At a limit ν ≤ ϱ, properness is as before. For the image: if U ∩ [α, σ_ν) is bounded in σ_ν, it lies in
  an earlier stage. If it is cofinal, then for ν < ϱ, σ_ν is a limit point of Z below sup Z, hence a record with
  x_{σ_ν} = Z ∩ σ_ν (L2), and Fact 3.1(b) gives U ∩ σ_ν = Z ∩ σ_ν; for ν = ϱ, Fact 3.1(b) gives U ∩ β = Z. Either way
  U ∩ [α, σ_ν) ⊆ {t_{ν′} : ν′ < ν}, whose image is {0}. ∎

*Proof of (b).* Take c = c_{ℓ,ℓ′} from (a) and apply Lemma 3.3 with α = 0, γ = ℓ and β = ℓ′; f is good, so it omits
infinitely many odd numbers on every L_t ∩ ℓ. For a test U, f′[U ∩ ℓ′] = f[U ∩ ℓ] ∪ f′[U ∩ [ℓ, ℓ′)]: the first set
omits infinitely many odd numbers, and the second is finite. A fixed well-order makes the choices canonical. ∎

*Proof of (c).* Let U′ be a test of q′ at a point y′ ≥ ℓ_q, and let X = U′ ∩ ℓ be infinite, of order type δ_0 + n
(δ_0 a limit, n < ω). Let β be the supremum of the first δ_0 points of X. Then β ≤ ℓ ≤ ℓ_q ≤ y′, and β ≠ ℓ_q (ℓ_q is 0
or a successor), so β < ℓ_q ≤ sup U′. By (L2) in q′, β is a record of q′ with x_β = U′ ∩ β; as β < ℓ_q, it is a record
of q. So X = x_β ∪ F, with F the last n points. Tests of q are tests of q′ with the same intersection with ℓ. ∎

*Where [Elc26] used the statement of Remark 3.2.* Only in the proof of its third local fact; here (c) and (d) replace
it. The other uses of regularity in [Elc26] (the request count of its §4, the ♦_θ of its §5) are replaced in §§5–6.

## 4. The column forcing

**Lemma 4.1 (projections). PROVED; refereed twice.** Let ξ ≤ α ≤ Λ.
- (i) r ↦ r↾ξ maps P_α into P_ξ and preserves ≤.
- (ii) If r ∈ P_α and p ≤ r↾ξ in P_ξ, let p ⊕ r have graph q_p, support I_p ∪ I_r, the tables of p on I_p, and for
  ζ ∈ I_r ∖ ξ the LF2-extension (Theorem 3.4(b)) of f^r_ζ from ℓ_{q_r} to ℓ_{q_p}. Then p ⊕ r ∈ P_α, p ⊕ r ≤ r,
  p ⊕ r ≤ p and (p ⊕ r)↾ξ = p.
- (iii) P_ξ is a complete suborder of P_α. For a P_ξ-statement φ and s ∈ P_α: s ⊩_{P_α} φ iff s↾ξ ⊩_{P_ξ} φ.

*Proof.* (i) is immediate from the definition. (ii) By induction on ζ ≤ α we show (p ⊕ r)↾ζ ∈ P_ζ and
(p ⊕ r)↾ζ ≤ r↾ζ. For ζ ≤ ξ, (p ⊕ r)↾ζ = p↾ζ (as I_r ∩ ξ ⊆ I_p). For ζ ∈ I_r ∖ ξ the table f′ is good for q_p (f^r_ζ is
good for q_r, hence for q_p by Theorem 3.4(c), and then 3.4(b) applies). (C_ζ) on an edge with both ends below ℓ_{q_r}:
it is an edge of q_r, and (p ⊕ r)↾ζ ≤ r↾ζ ⊩ (C_ζ) there. On an edge with an endpoint ≥ ℓ_{q_r}, f′ is proper, so
(C_ζ) is vacuous. (iii) If A ⊆ P_ξ is a maximal antichain and r ∈ P_α, take a ∈ A and p ≤ r↾ξ, a; then p ⊕ r ≤ r, a.
For the second claim: if s↾ξ ⊮ φ, some p ≤ s↾ξ forces ¬φ, and p ⊕ s ≤ s, p. ∎

**Lemma 4.2 (density). PROVED; refereed twice; fixes G1-B and G2-M1 applied.** For r ∈ P_α, δ < λ and Y ⊆ α with
|Y| ≤ η, there is r′ ≤ r with ℓ_{q_{r′}} > δ and Y ⊆ I_{r′}; and there is r′ ≤ r whose graph has a top y′ with
p(y′) ≥ max(δ, ℓ_{q_r}).

*Proof.* Lengthen q_r to q′ by Fact 3.1(c) and apply Lemma 4.1(ii) with ξ = 0 and p = q′. To add the indices of
Y ∖ I_r, give each of them, simultaneously, an LF1-colouring of the lengthened graph (Theorem 3.4(a) applied to q′ on
[0, ℓ_{q′})). It is proper, so (C_ξ) holds vacuously, and it is good (finite image on tests). That the restrictions to
the new indices ξ lie in P_ξ follows by the same induction on ξ as in Lemma 4.1(ii). The new support has size ≤ η. The
old columns are unchanged, and r′↾ζ ≤ r↾ζ still forces (C_ζ). ∎

**Lemma 4.3 (fusion). PROVED; refereed twice.** Let δ < λ be a limit and (r_ν : ν < δ) descending in P_Λ, with
ℓ_ν = ℓ_{q_{r_ν}} strictly increasing, such that for every limit ν < δ, r_ν is the fusion of (r_{ν′} : ν′ < ν) in
the following sense. The *fusion* r_δ has ℓ* = sup_ν ℓ_ν; graph ⋃_ν q_{r_ν} plus the point ℓ*, a blank if cf δ = ω
and a mark if cf δ > ω; support I = ⋃_ν I_{r_ν}; and f_ξ = ⋃_ν f^{r_ν}_ξ (over the ν with ξ ∈ I_{r_ν}) plus
f_ξ(ℓ*) = 0. Then r_δ ∈ P_Λ and r_δ ≤ r_ν for all ν. Consequently every P_α is < λ-strategically closed, hence
< λ-distributive.

*Proof.* ℓ* < λ by regularity of λ, and cf ℓ* = cf δ, so ℓ* is a blank (cofinality ω) or a mark (uncountable
cofinality). (L1) and (L2) are inherited: every test and every point involved lies below some ℓ_ν. (L3′) for the mark
ℓ*: C = {ℓ*_ν : ν < δ limit}, where ℓ*_ν = sup_{ν′<ν} ℓ_{ν′} is the point appended at step ν, is club in ℓ* (a limit
of such points is the point of the limit step), and consists of blanks and marks. Tables: each test lies below some
ℓ_ν with ξ ∈ I_{r_ν}, where f_ξ agrees with the good table f^{r_ν}_ξ; ℓ* lies in no test. |I| ≤ |δ|·η = η. (C_ξ): by
induction on ξ, r_δ↾ξ ∈ P_ξ and r_δ↾ξ ≤ r_ν↾ξ; every edge {t, y} has y < ℓ* (ℓ* is not a top), so it lies in some
q_{r_ν} with ξ ∈ I_{r_ν}, and r_ν↾ξ forces (C_ξ) there. In the closure game of length < λ, the second player
strengthens to a strictly longer condition at successor moves and plays the fusion of the whole play so far at limits.
Player I's moves need not lengthen; the lemma is applied to the second player's subsequence, whose fusion is that of
the whole play. ∎

**Lemma 4.4 (size, chain condition). PROVED; refereed twice.** |Q_η| = λ; |P_α| ≤ λ for α < Λ;
P_Λ = ⋃_{α<Λ} P_α has size ≤ Λ; and P_Λ is Λ-Knaster.

*Proof.* A condition of Q_η is a length < λ and, at each point, a type and a subset of the length of size ≤ η: at most
λ·(λ^η)^η = λ by (G1). For α < Λ: supports in [α]^{≤η}, with λ^η = λ; tables, (2^η)^η = λ. Supports have size
≤ η < cf Λ, so P_Λ = ⋃_{α<Λ} P_α. Knaster: given Λ conditions, thin out to Λ with one graph q; by the Δ-system lemma
(Λ regular, ν^η ≤ λ^η = λ < Λ for ν < Λ) to a Δ-system with root R; then to one assignment of tables on R
((2^η)^η = λ < Λ choices). For two such r and r′, the union (q, I_r ∪ I_{r′}, the tables of either) is a condition
below both, by induction on ξ as in Lemma 4.1(ii). ∎

**Lemma 4.5 (preservation). PROVED; refereed twice.** P_Λ preserves cardinals, cofinalities and GCH.

*Proof.* < λ-distributivity (Lemma 4.3) adds no sequences of ordinals of length < λ: cardinals ≤ λ, the regularity of
λ and cofinalities < λ are preserved, and so is 2^ν for ν < λ. The Λ-chain condition (Lemma 4.4) preserves cardinals
and cofinalities ≥ Λ. Nice names: 2^λ ≤ (Λ^λ)^λ = Λ, and 2^ρ ≤ (Λ^λ)^ρ = 2^ρ for ρ ≥ Λ, by (G1) and (G4). ∎

**Lemma 4.6 (bookkeeping: a column for every g). PROVED; refereed twice; [Elc26, §3].** The names g_ξ can be chosen
so that, in V[F] (F P_Λ-generic), every g: λ → ω1 equals g_ξ^F for some ξ. For that ξ, f_ξ := ⋃_{r∈F} f^r_ξ is a
total map λ → ω with (C): t ∈ L_y and f_ξ(t) = f_ξ(y) imply g(t) = g(y). Consequently every subgraph Y of
G := ⋃_{r∈F} G_{q_r} with χ(Y) ≤ ℵ1 is countably chromatic.

*Proof.* For α < Λ, a nice P_α-name for a map λ → ω1 consists of λ maximal antichains of P_α (each of size
≤ λ = |P_α|) with values in ω1: there are at most (λ^λ·ω1^λ)^λ = Λ of them. Fix a bijection π: Λ → Λ × Λ with
π(ξ) = (α, γ) ⇒ α ≤ ξ, and at stage ξ let g_ξ be the γ-th nice P_α-name (in an enumeration fixed at stage α), read
as a P_ξ-name by Lemma 4.1(iii). In V[F], g has a nice P_Λ-name. Its antichains have size ≤ λ (Λ-c.c.) and involve
≤ λ conditions with supports of size ≤ η, so they lie in some P_α (α < Λ), where they remain maximal; so the name is
some g_ξ. f_ξ is total by Lemma 4.2. If t ∈ L_y and f_ξ(t) = f_ξ(y), pick r ∈ F with y < ℓ_{q_r} and ξ ∈ I_r: then
r↾ξ ⊩ (C_ξ), so g(t) = g(y). For the last claim, extend a proper ω1-colouring of Y to g: λ → ω1 (Fact 2.0). g differs
on every edge of Y, hence so does f_ξ. ∎

**Lemma 4.7 (the graph). PROVED; refereed twice.** G has vertex set λ, is triangle-free, and every subgraph on < λ
vertices is countably chromatic.

*Proof.* The vertex set is λ by Lemma 4.2. A triangle would lie in some G_{q_r} (Fact 3.1(a)). A set of < λ vertices
lies below some ℓ_{q_r} with r ∈ F; G↾ℓ_{q_r} = G_{q_r} (later tops lie above ℓ_{q_r}), and the LF1-colouring of
G_{q_r} in V is proper in V[F]. ∎

## 5. The classification at a step: the (W) repair

**Setting.** At step a of the recursion of Theorem 7.1 we are given: a condition r ∈ P_Λ; pairwise disjoint blocks
S_c (c < a) of column indices, with S_{<a} = ⋃_{c<a} S_c, and an injection j on S_{<a} with j[S_c] ⊆ {c} × η (so
j[S_{<a}] ⊆ D_a and j[S_{<a}] ∩ D_b = j[S_{<b}] for b ≤ a); Row's move (z_a, T_a, 𝒲_a); and e_a↾S_{<a} := τ∘z_a∘j,
with values in E*. h is the name, fixed in the proof of Theorem 7.1, of the colouring to be refuted.

**Definition 5.1.** A *request at a* is R = (k, W, w) with k < η, W ∈ 𝒲_a and w: W → ω1. For a *partial row* E (a map
from a set of column indices containing S_{<a} into ω), a *witness for (R, E)* is a top t with h(t) = k,
f_ξ(t) = E(ξ) for ξ ∈ dom E, and g_ξ(t) = w(j(ξ)) for ξ ∈ S_{<a} with j(ξ) ∈ W. B(R, E) is the P_Λ-name for the set
of labels p(t) of such witnesses.

**Lemma 5.2 (the count). PROVED; refereed twice.** There are at most η requests at a. (Without window commitments,
with J ranging over [D_a]^{<η}, there would be η^{<η} ≥ η^ω = λ.)

*Proof.* η · Σ_{W∈𝒲_a} ω1^{|W|} ≤ η · η · sup_{ν<η} 2^{ν+ℵ1} = η, by (G2). ∎

**The classification** ([Elc26, §4], restricted to these requests). Enumerate the requests as (R_ν : ν < ν_a), with
ν_a ≤ η. Build a descending chain (r_ν) with strictly increasing lengths, fusion at limits (Lemma 4.3), and partial
rows E_ν, starting from r_0 = r and E_0 = e_a↾S_{<a}. At slot ν, call an index *fresh* if it is not in
S_{<a} ∪ dom E_ν, and ask:

  (∗) are there d (a map from ≤ η fresh indices into {0, 2}), s ≤ r_ν and δ < λ with s ⊩ B(R_ν, E_ν ∪ d) ⊆ δ?

If so, R_ν is *negative* with bound δ_ν = δ: let r_{ν+1} ≤ s be strictly longer, and E_{ν+1} = E_ν ∪ d. If not, R_ν
is *positive*: r_{ν+1} ≤ r_ν is strictly longer, and E_{ν+1} = E_ν. At limits E_ν = ⋃_{ν′<ν} E_{ν′}. At the end put
S_a = dom E_{ν_a} ∖ S_{<a} (|S_a| ≤ η), extend j injectively to S_a with j[S_a] ⊆ {a} × η, and let e_a = E_{ν_a}.
Choose γ_a < λ above every negative bound (there are ≤ η of them, and λ is regular), and r*_a ≤ r_{ν_a} (Lemma 4.2)
with length > max(γ_a, ℓ(r_{ν_a})) and S_{≤a} ⊆ I_{r*_a}.

**Lemma 5.3. PROVED; refereed twice.**
- (i) If R_ν is negative, then r*_a ⊩ B(R_ν, e_a) ⊆ δ_ν ⊆ γ_a.
- (ii) (*Robust positivity.*) If R_ν = (k, W, w) is positive, then for every s ≤ r*_a, every set X of ≤ η column
  indices disjoint from S_{≤a}, every d′: X → {0, 2} and every δ < λ, there are s′ ≤ s and a top t with p(t) ≥ δ,
  t < ℓ_{q_{s′}} and dom e_a ∪ X ⊆ I_{s′}, such that s′ ⊩ "t is a witness for (R_ν, e_a ∪ d′)". In particular
  f^{s′}_ξ(t) = (e_a ∪ d′)(ξ) for ξ ∈ S_{≤a} ∪ X, and s′↾ξ ⊩ g_ξ(t) = w(j(ξ)) for ξ ∈ S_{<a} with j(ξ) ∈ W.
- (iii) (*Downward closure.*) In (ii), t is also a witness for (k, J, w↾J) for every J ⊆ W.

*Proof.* (i) r*_a ≤ s_ν ⊩ B(R_ν, E_ν ∪ d_ν) ⊆ δ_ν, and e_a ⊇ E_ν ∪ d_ν; a witness for more prescriptions is a
witness for fewer, so B(R_ν, e_a) ⊆ B(R_ν, E_ν ∪ d_ν). (ii) Put d = (e_a↾(S_a ∖ dom E_ν)) ∪ d′. Its domain has ≤ η
indices, all fresh at slot ν (the later additions to S_a were fresh when added, and X misses S_{≤a} ⊇ dom E_ν), and
its values lie in {0, 2}. Since s ≤ r*_a ≤ r_ν and R_ν is positive, s ⊮ B(R_ν, E_ν ∪ d) ⊆ δ, and E_ν ∪ d = e_a ∪ d′.
So some s₁ ≤ s forces a witness of label ≥ δ. Strengthen (Lemma 4.2, and deciding an ordinal) to s′ that decides such
a witness t, with t < ℓ_{q_{s′}} and S_{≤a} ∪ X ⊆ I_{s′}. So s′ decides that t is a top, which is what makes
f^{s′}_ξ(t) a ground-model value (G2-M5), and s′ ⊩ f_ξ(t) = f^{s′}_ξ(t) gives the table values. The g-part passes to
s′↾ξ by Lemma 4.1(iii). (iii) Fewer constraints. ∎

**Lemma 5.4 (the invariant). PROVED; refereed twice.** Let r⁺ ≤ r*_a, and let y be a top with p(y) = γ_a such that
r⁺ forces h(y) = k_a, f_ξ(y) = e_a(ξ) for ξ ∈ S_{≤a}, and g_ξ(y) = u_a(j(ξ)) for ξ ∈ S_{<a}. Then every request
(k_a, W, u_a↾W) with W ∈ 𝒲_a is positive.

*Proof.* It is some R_ν. If it were negative, r⁺ ≤ r*_a would force B(R_ν, e_a) ⊆ γ_a by Lemma 5.3(i), while y is
forced to be a witness for (R_ν, e_a) with label γ_a. ∎

**Remark 5.5 (why window commitments). PROVED; read by G2; not used in any proof.** The trial at a later step a′
needs positivity exactly for (k_a, J_{aa′}, u_a↾J_{aa′}), and J_{aa′} is known only at step a′. Lemma 5.3(iii) turns positivity of
(k_a, W, u_a↾W) into positivity for every J ⊆ W, and the non-faultiness of Row's move at a′ gives J_{aa′} ⊆ W for
some W ∈ 𝒲_a. Some commitment of this kind is needed, because cf([η]^{<η}, ⊆) > η: given A_ι ∈ [η]^{<η} (ι < η), pick
x_n ∉ ⋃{A_ι : ι < μ_n, |A_ι| ≤ μ_n}; then {x_n : n < ω} lies in no A_ι. So no family of η windows fixed in advance
covers all small sets.

## 6. The trial at a step, scheduled by phases

**Invariant.** (Inv_b): (k_b, u_b) is stored, and every request (k_b, W, u_b↾W) with W ∈ 𝒲_b was positive at step b.

**Lemma 6.1 (the trial). PROVED; refereed twice; hypotheses made explicit (G1-A).** Assume that r_0 ⊩ "h: λ → η is
a proper colouring of G"; that for every b ≤ a the classification of §5 has been run at step b, giving S_b, e_b, γ_b
and r*_b, with the base conditions descending (r*_a ≤ r*_b ≤ r_0 for b < a); that (Inv_b) holds for all b < a; and that
Row's move at a is not faulty. Then there are k_a < η and u_a: D_a → ω1 such that (Inv_a) holds and no targeted
dangerous pair (b, a) is a match.

*Proof.*

**Data.** Let B = {b ∈ T_a : |J_ba| < η}. For b ∈ B fix W_b ∈ 𝒲_b with J_ba ⊆ W_b (the move is not faulty), and let
R_b = (k_b, W_b, u_b↾W_b), positive at step b by (Inv_b). Put Ξ_b = {ξ ∈ S_{<b} : j(ξ) ∈ J_ba}; |Ξ_b| ≤ |J_ba| < η.

*Claim 6.2. For ξ ∈ S_{≤b}: e_a(ξ) = e_b(ξ) iff ξ ∈ Ξ_b.* For ξ ∈ S_{<b}, e_a(ξ) = τz_a(j(ξ)) and
e_b(ξ) = τz_b(j(ξ)), with j(ξ) ∈ D_b, and τ is injective. For ξ ∈ S_b, e_b(ξ) ∈ {0, 2} while e_a(ξ) ∈ E*.

**Phases.** |B| ≤ |a| ≤ η and |S_{<a}| ≤ η. Write B = ⋃_n B_n (disjoint) and S_{<a} = ⋃_n Z_n with |B_n|, |Z_n| ≤ μ_n
and |Ξ_b| ≤ μ_n for b ∈ B_n (enumerate B as (b_γ : γ < |B|) and put b_γ in B_n for the least n with γ < μ_n and
|Ξ_{b_γ}| ≤ μ_n). Let V_n = ⋃_{m≤n}(Z_m ∪ ⋃_{b∈B_m} Ξ_b): these sets increase, |V_n| ≤ μ_n, and ⋃_n V_n = S_{<a}. Let
Π_n = {(σ, b) : σ: V_n → ω1, b ∈ B_n, σ(ξ) = u_b(j(ξ)) for all ξ ∈ Ξ_b}; |Π_n| ≤ ω1^{μ_n}·μ_n = μ_n⁺ by (G3). The
ladder steps i < η are split into the *phases* Φ_n = [μ_{n−1}⁺, μ_n⁺) (with μ_{−1}⁺ := 0), of order type μ_n⁺; every
phase boundary μ_n⁺ is a limit ordinal, and sup_n μ_n⁺ = η. Fix maps π_n: Φ_n → Π_n ∪ {void} covering Π_n. A step
i ∈ Φ_n is *selected*, with π_n(i) = (σ_i, b_i), or *unused*. Write n(i) for the phase of i, and ℋ_i for the set of
*histories at i*, the maps V_{n(i)} → ω1. (This replaces ♦_θ of [Elc26, §5]. At a regular θ one would need θ phases
of length θ; at cofinality ω there are ω phases, each of length < η.)

**The construction.** For i ≤ η we build a common graph q^i and support I^i (|I^i| ≤ η), conditions r^i_σ
(σ ∈ ℋ_i, i < η) with graph q^i and support I^i, and tops t_i (i < η), such that:
- (T1) r^0_σ = r*_a, and for i′ < i and σ ∈ ℋ_i, r^i_σ ≤ r^{i′}_{σ↾V_{n(i′)}};
- (T2) (*dependency invariant*) for ξ ∈ I^i, the table f^{r^i_σ}_ξ depends only on σ↾(V_{n(i)} ∩ (ξ + 1));
- (T3) ℓ(q^i) ≤ p(t_i) and t_i < ℓ(q^{i+1}); so L_{t_i} ∩ ℓ(q^i) = ∅.

*Successor step i → i + 1, i ∈ Φ_n.* Let ℓ = ℓ(q^i). Note that i + 1 ∈ Φ_n, so ℋ_{i+1} = ℋ_i.
- *Selected, π_n(i) = (σ_sel, b).* σ_sel ∈ ℋ_i and r^i_{σ_sel} ≤ r*_a ≤ r*_b. Apply Lemma 5.3(ii) at step b to R_b
  with s = r^i_{σ_sel}, X = I^i ∖ S_{≤b}, d′(ξ) ∈ {0, 2} ∖ {e_a(ξ)} for ξ ∈ X (take 0 if ξ ∉ S_{≤a}), and δ = ℓ. This
  gives s_i := s′ and a top t_i with p(t_i) ≥ ℓ, s_i ⊩ h(t_i) = k_b, f^{s_i}_ξ(t_i) = e_b(ξ) for ξ ∈ S_{≤b} and
  = d′(ξ) for ξ ∈ X, and s_i↾ξ ⊩ g_ξ(t_i) = u_b(j(ξ)) for ξ ∈ Ξ_b (since J_ba ⊆ W_b; this is the downward closure
  5.3(iii)). Put q^{i+1} = q_{s_i}, I^{i+1} = I_{s_i} and r^{i+1}_{σ_sel} = s_i. For σ ≠ σ_sel let
  ζ = min{ξ ∈ V_n : σ(ξ) ≠ σ_sel(ξ)}, and let r^{i+1}_σ have graph q_{s_i}, support I_{s_i}, the tables of s_i at
  ξ < ζ, and at ξ ≥ ζ the LF2-extension (Theorem 3.4(b), fixed choice function) of its own table f^{r^i_σ}_ξ (of ∅
  if ξ ∉ I^i) to ℓ(q_{s_i}), with prescribed value 1 at t_i. This is allowed: t_i has no neighbour below ℓ, since
  L_{t_i} ⊆ (p(t_i), t_i).
- *Unused.* Take q^{i+1} ≤ q^i with a new top t_i and p(t_i) ≥ ℓ (Fact 3.1(c)), I^{i+1} = I^i, and let r^{i+1}_σ
  consist of the LF2-extensions of the tables of r^i_σ with value 1 at t_i.

*Claim 6.3. The r^{i+1}_σ are conditions, and (T1)–(T3) hold.* For σ_sel this is Lemma 5.3(ii). At unused steps it is
Lemma 4.1(ii), with the LF2-extensions taken with prescribed value 1 at t_i: Theorem 3.4(b) with y* = t_i, which is
admissible because L_{t_i} ⊆ (p(t_i), t_i) and p(t_i) ≥ ℓ (G2-M2). For σ ≠ σ_sel we show by induction on ξ that
r^{i+1}_σ↾ξ ∈ P_ξ and r^{i+1}_σ↾ξ ≤ r^i_σ↾ξ. For ξ ≤ ζ, r^{i+1}_σ↾ξ = s_i↾ξ ≤ r^i_{σ_sel}↾ξ = r^i_σ↾ξ, the last
equality by (T2) at i (σ and σ_sel agree on V_n ∩ (ξ′ + 1) for every ξ′ < ζ). For ξ ∈ I_{s_i} ∖ ζ the table is good
(Theorem 3.4(b)); (C_ξ) holds on edges below ℓ because r^{i+1}_σ↾ξ ≤ r^i_σ↾ξ (if ξ ∈ I^i), and vacuously on edges with
an endpoint ≥ ℓ (the extension is proper there; for ξ ∉ I^i the whole table is proper). (T2): for ξ ∈ I^{i+1},
"ξ < ζ" holds iff σ and σ_sel agree on V_n ∩ (ξ + 1); in that case the table is f^{s_i}_ξ, and otherwise it is a fixed
function of f^{r^i_σ}_ξ, q^{i+1} and t_i. (T3) holds by construction.

*Claim 6.4 (values at t_i). For ξ ∈ I^i and every σ ∈ ℋ_i, f^{r^{i+1}_σ}_ξ(t_i) is even or 1.* At a selected step, at
σ_sel and at ξ < ζ the value is e_b(ξ) ∈ E* ∪ {0, 2} or d′(ξ) ∈ {0, 2}; at ξ ≥ ζ it is 1. At an unused step it is 1.
These values persist, since tables only grow along histories.

*Limit step i ≤ η.* By (T1) and (T3), β_i := sup_{i′<i} ℓ(q^{i′}) = sup_{i′<i} t_{i′}. For σ ∈ ℋ_i (i < η) the
sequence (r^{i′}_{σ↾V_{n(i′)}} : i′ < i) is descending, with the common graphs q^{i′}.
- If i < η: q^i is ⋃_{i′<i} q^{i′} plus the point β_i as a record with x_{β_i} = X_i := {t_{i′} : i′ < i};
  I^i = ⋃_{i′<i} I^{i′}; and r^i_σ consists of the union tables plus the value 0 at β_i.
- If i = η: q^η is ⋃_{i′<η} q^{i′} plus y := β_η as a top with p(y) = γ_a and L_y = X_η. For a *full history*
  v: S_{<a} → ω1 and ξ ∈ I^η let F^v_ξ = ⋃_{i<η} f^{r^i_{v↾V_{n(i)}}}_ξ, a table on y. By (T2), F^v_ξ depends only on
  v↾(S_{<a} ∩ (ξ + 1)).

*Claim 6.5 (legality).* (L1) for X_i: for i′ < i with X_i ∩ t_{i′} ≠ ∅, sup(X_i ∩ t_{i′}) = sup_{i″<i′} t_{i″} <
ℓ(q^{i′}) ≤ p(t_{i′}) by (T3). (L2) for X_i: its limit points below its supremum are the β_{i′} (i′ < i a limit),
which are records of q^{i′} with x_{β_{i′}} = X_i ∩ β_{i′}. x_{β_i} has limit type i < η. L_y has type η, cf y = ω,
and p(y) = γ_a < ℓ(q^0) ≤ p(t_0) < min L_y, since ℓ(r*_a) > γ_a. Old tests and (L3′) are untouched, and y lies in no
test.

*Claim 6.6 (omission on X_i: the direct check of Remark 3.2).* For every limit i ≤ η, every history (σ ∈ ℋ_i, or a
full history v if i = η) and every ξ ∈ I^i, the union table omits infinitely many odd numbers on X_i. If ξ ∈ I^0,
every value on X_i is even or 1 (Claim 6.4). Otherwise ξ first appears at some step m + 1 (ξ ∈ I^{m+1} ∖ I^m; at
limits supports are unions), with m < i; write m = δ + k with δ = 0 or a limit, and k < ω. The table of ξ at step
m + 1 is good for q^{m+1}, which contains the record x_{β_δ} = X_δ when δ > 0, so it omits infinitely many odd numbers
on X_δ. The k + 1 values at t_δ, …, t_m are arbitrary, and at t_{i′} with m < i′ < i the values are even or 1 (Claim
6.4). So the odd values used on X_i are those used on X_δ, plus at most k + 2 more. ∎ Hence for i < η every r^i_σ is
good; each (C_ξ) concerns edges below some ℓ(q^{i′}) (β_i carries no edge), so r^i_σ ∈ P_Λ, and (T1), (T2) hold,
exactly as in Lemma 4.3. (This is the η-form of the limit step of [Elc26, §5]; no regularity is used.)

*Claim 6.7 (coincidences).* Let v be a full history, i < η and ξ ∈ S_{≤a} with F^v_ξ(t_i) = e_a(ξ). Then i is
selected, ξ ∈ Ξ_{b_i}, v(ξ) = u_{b_i}(j(ξ)), and r^{i+1}_{v↾V_{n(i)}}↾ξ = s_i↾ξ ⊩ g_ξ(t_i) = u_{b_i}(j(ξ)).
*Proof.* ξ ∈ S_{≤a} ⊆ I^0. At an unused step, or at ξ ≥ ζ, the value is 1, which is not in E* ∪ {0, 2}. Otherwise
(σ := v↾V_{n(i)} equals σ_i, or ξ < ζ) the value is f^{s_i}_ξ(t_i): it is d′(ξ) ≠ e_a(ξ) if ξ ∈ X, and e_{b_i}(ξ) if
ξ ∈ S_{≤b_i}. So ξ ∈ S_{≤b_i} and e_{b_i}(ξ) = e_a(ξ), that is, ξ ∈ Ξ_{b_i} (Claim 6.2). Then ξ ∈ V_{n(i)}, and σ
agrees with σ_i at ξ (σ = σ_i, or ξ < ζ), so v(ξ) = σ_i(ξ) = u_{b_i}(j(ξ)), as (σ_i, b_i) ∈ Π_{n(i)}. ∎

**Realising the answers** ([Elc26, §5]). Enumerate I^η increasingly as (ξ_κ : κ < κ*), κ* < λ. We choose the values
v(ξ) (ξ ∈ S_{<a}) in this order, together with a descending sequence (p_κ) with strictly increasing lengths, fusion at
limits and p_κ ∈ P_{ξ_κ}, satisfying:

  (R_κ) p_κ ≤ r^i_σ↾ξ_κ for every i < η and every σ ∈ ℋ_i with σ(ξ) = v(ξ) for all ξ ∈ V_{n(i)} ∩ ξ_κ, and p_κ has
  graph ⊇ q^η.

p_0 = q^η ∈ P_0 satisfies (R_0). At κ: if ξ_κ ∈ S_{<a}, choose p′ ≤ p_κ in P_{ξ_κ} deciding g_{ξ_κ}(y), and let
v(ξ_κ) be the decided value; otherwise p′ = p_κ. Now F^v_{ξ_κ} is determined. Let c_{ξ_κ} = e_a(ξ_κ) if
ξ_κ ∈ S_{≤a}, and otherwise the least odd number not in F^v_{ξ_κ}[L_y] (Claim 6.6). Let p_{κ+1} be p′ plus the column
ξ_κ with table F^v_{ξ_κ} ∪ {(y, c_{ξ_κ})}, LF2-extended properly over [y + 1, ℓ(q_{p′})), and then lengthened.

*Claim 6.8. p_{κ+1} ∈ P_{ξ_κ+1}, and (R_{κ+1}) holds.* The table is good: on [0, y] it is good for q^η (Claim 6.6 on
L_y; all other tests of q^η are inherited), hence for q_{p′} by Theorem 3.4(c), and LF2 keeps it good. (C_{ξ_κ})
under p′:
- an edge below y lies in some q^i with ξ_κ ∈ I^i; with σ = v↾V_{n(i)} (consistent with v), p′ ≤ p_κ ≤ r^i_σ↾ξ_κ,
  which forces (C_{ξ_κ}) there (the tables agree, by (T2));
- an edge {t_i, y}: if ξ_κ ∉ S_{≤a}, then c_{ξ_κ} ∉ F^v_{ξ_κ}[L_y], so the values differ. If ξ_κ ∈ S_{≤a} and
  F^v_{ξ_κ}(t_i) = e_a(ξ_κ), Claim 6.7 gives ξ_κ ∈ S_{<a} and p′ ≤ r^{i+1}_{v↾V_{n(i)}}↾ξ_κ = s_i↾ξ_κ ⊩
  g_{ξ_κ}(t_i) = u_{b_i}(j(ξ_κ)) = v(ξ_κ), while p′ ⊩ g_{ξ_κ}(y) = v(ξ_κ);
- edges with an endpoint > y: the extension is proper.

(R_{κ+1}) holds below ξ_κ by p′ ≤ p_κ, and at ξ_κ because F^v_{ξ_κ} ⊇ f^{r^i_σ}_{ξ_κ} for every σ consistent with v
up to ξ_κ, by (T2); I^η has no points strictly between ξ_κ and ξ_{κ+1}. At limits κ use Lemma 4.3 (the chain lies in
P_Λ, and the support of the fusion lies below sup_{κ′<κ} ξ_{κ′}). ∎

Let p* be the fusion at κ*. It extends every r^i_{v↾V_{n(i)}} (all of I^η has been processed), in particular
r*_a = r^0 and every s_i with σ_i = v↾V_{n(i)}. Put u_a(j(ξ)) = v(ξ) for ξ ∈ S_{<a} and u_a = 0 elsewhere on D_a, and
choose p** ≤ p* deciding h(y) = k_a.

*(Inv_a).* p** ≤ r*_a forces h(y) = k_a, f_ξ(y) = c_ξ = e_a(ξ) for ξ ∈ S_{≤a}, and g_ξ(y) = v(ξ) = u_a(j(ξ)) for
ξ ∈ S_{<a}; and p(y) = γ_a. So Lemma 5.4 applies.

*No targeted match.* Let b ∈ B with k_b = k_a and u_b↾J_ba = u_a↾J_ba; say b ∈ B_n, and let σ = v↾V_n. For ξ ∈ Ξ_b,
j(ξ) ∈ J_ba, so σ(ξ) = v(ξ) = u_a(j(ξ)) = u_b(j(ξ)): (σ, b) ∈ Π_n. Let i ∈ Φ_n with π_n(i) = (σ, b). Then
r^{i+1}_σ = s_i ⊩ h(t_i) = k_b, and p** ≤ s_i. So p** ⊩ h(t_i) = k_a = h(y), with {t_i, y} an edge of G and
p** ≤ r_0: a contradiction. ∎

*What the phases need.* Only |V_n| ≤ μ_n < η, |Π_n| ≤ μ_n⁺ ≤ |Φ_n|, and ω phases filling a ladder of type η. No ♦ and
no regularity. Every set here (B_n, Ξ_b, V_n, Π_n) is computed at step a from Row's move and the earlier data.

## 7. The η-form of [Elc26]'s Theorem B

**Re-check of the third-party result.** [Elc26, §§1, 3–5] are **PROVED** here in the η-form written out in §§2–6 (the
regular-θ form is the same argument with ♦_θ in place of the phases). [Elc26, §2] (the forcing that prepares the
matrix, its Engelking–Karłowicz codes and the matrix property (M)) and the auxiliary graph of its §1 were re-read, with
no error found; they are not written out here and not used by Theorems 7.1 and 8.1. The author agent of our working
notes re-derived [Elc26, §§1–5] at a regular uncountable θ under GCH, line by line, and found no error; this agrees with
our earlier blind review of [Elc26] ([D, §2]). Three wording points, none affecting correctness: (i) in [Elc26, §5],
the choices described as depending only on the old table, the graph and t_i also depend on whether the history agrees
with the selected one up to the index (as the following sentence there says); (ii) the request count of [Elc26, §4]
uses θ^{<θ} = θ twice (for J and for w); (iii) the ♦_θ step of [Elc26, §5] also uses the regularity of θ (a set of
labels of size < θ is bounded).

**Which hypotheses each step uses, and what replaces them at η⁺.**

| [Elc26] | uses, at a regular θ | here, at η (cf η = ω) |
|---|---|---|
| §1 graph order | tops of cofinality θ, ladders of type θ | tops of cofinality ω, ladders of type η, (L3′) (Definition 2.4) |
| §1 local facts | the prefix statement of Remark 3.2 (true at regular θ) | Theorem 3.4: not needed; all tests checked directly |
| §1 limit rule, size, chain condition | GCH, λ^{<λ} = λ | the same (Lemmas 4.3, 4.4) |
| §1 auxiliary graph; §2 (matrix forcing, codes, (M), ♦_θ) | θ^{<θ} = θ, < θ-closure, λ ≤ 2^θ, the chromatic number of the auxiliary graph | **not used**: replaced by Row's winning strategy in 𝔊^{T,W}_η |
| §3 columns | supports ≤ θ, maps into θ, λ^θ = λ | supports ≤ η, maps into ω1 only, λ^η = λ (Lemmas 4.1–4.6) |
| §4 requests | θ^{<θ} = θ requests | ≤ η requests, by (W) and η strong limit (Lemmas 5.2–5.4) |
| §5 scheduling | ♦_θ, θ^{<θ} = θ, regularity | phases (Lemma 6.1), (G3) |
| §5 limits, realising the answers | direct omission check; fusion of length < λ | the same (Claims 6.6, 6.8) |

**What is re-proved and what is new.**
- *Re-proved in η-form (the architecture is [Elc26]'s):* the graph order and triangle-freeness (Fact 3.1; [Elc26,
  §1]); the local colouring facts (Lemma 3.3, Theorem 3.4(a)–(c); [Elc26, §1]); the column forcing: projections,
  density, fusion, chain condition, preservation, bookkeeping and the graph (Lemmas 4.1–4.7; [Elc26, §§1, 3]); the
  classification and robust positivity (the classification of §5, Lemmas 5.3(i)–(ii) and 5.4; [Elc26, §4]); the
  trial: histories, copying with the dependency invariant, limits, realising the answers and the final contradiction
  (Lemma 6.1 apart from its scheduling; [Elc26, §5]); the lower-bound recursion (Theorem 7.1; [Elc26, §§4–5]).
- *New here:* the legality rule (L3′) ("no top" in the clubs of marks), needed because tops have cofinality ω; the
  replacement of the prefix statement by direct omission checks on every new test (Remark 3.2, Theorem 3.4(c)–(d),
  Claim 6.6); the games with targets and window commitments, and the (W) repair: at most η requests (Lemma 5.2) and the
  downward closure of positivity (Lemma 5.3(iii), called Lemma 2.1 in our working notes); the phase scheduling without
  ♦ (Lemma 6.1); supports of size η with ω1-valued replies; the replacement of the matrix (M) by a winning strategy for
  Row (Theorem 7.1); and the window covering for the natural rows (Proposition 8.3).

**The exact hypotheses of the η-version.** V ⊨ ZFC + GCH; η singular with cf η = ω; Row has a winning strategy in
𝔊^{T,W}_η in V. Nothing else: no ♦, no matrix property, no auxiliary graph, no □ and no large cardinals. The
conclusion is weaker than [Elc26]'s gap property, which is impossible at a singular width [D, Cor 7.2]; replies in ω1
give control only of subgraphs of chromatic number ≤ ℵ1.

**Theorem 7.1 (η-version of [Elc26]'s Theorem B). PROVED; refereed twice; bookkeeping fixes G1-C and G2-M3.** Under
these hypotheses, P_Λ forces χ(G) = λ.

*Proof.* Suppose r_0 ⊩ "h: λ → η is a proper colouring of G", and fix Row's winning strategy Σ. By recursion on a < λ,
in V, build: one global chain, consisting of the classification conditions of each step followed by r*_a, with
strictly increasing lengths and the fusion of Lemma 4.3 at every limit of the chain (every initial part has length
< λ); the blocks S_a with j; Row's moves (z_a, T_a, 𝒲_a) = Σ(earlier moves); and Opponent's moves (k_a, u_a).
- At step a, let r be r_0 (if a = 0), r*_{a−1} (if a is a successor), or the fusion of the chain so far (if a is a
  limit). The first condition of the classification at a is this r itself; it is listed once in the chain (G2-M3).
- Row's move at a is not faulty: otherwise the play so far, which has had no targeted match, would be lost by Σ.
- Run §5 from r to get S_a, e_a, γ_a and r*_a ≤ r ≤ r_0.
- Run Lemma 6.1 to get (k_a, u_a) with (Inv_a) and no targeted match at a. The conditions of the trial are discarded.
- Bookkeeping (G1-C): the global chain is descending with strictly increasing lengths (r*_a is chosen longer than
  r_{ν_a}); a fusion taken at a limit slot inside one step's classification is the fusion of the whole chain so far,
  since the chain is descending; so every limit member of the global chain is a fusion, as Lemma 4.3 requires, and
  the hypotheses of Lemma 6.1 (descending base conditions, the data of §5 at every b ≤ a) hold at each step.

After λ steps this is a play according to Σ with no faulty move and no targeted match, so Opponent wins it: a
contradiction. (Untargeted matches are irrelevant in 𝔊^{T,W}_η, and Lemma 6.1 excludes only targeted ones.)
Σ is used only in V, on this one play, whose moves are ground-model objects read off from forcing decisions. So no
condition forces a proper η-colouring of G, and χ(G) ≥ λ = |G|. ∎

## 8. The conditional theorem

**Theorem 8.1 (as stated in §1.1). PROVED; refereed twice (G1: HOLDS; G2: PROVED as a conditional).** V ⊨ ZFC +
GCH, cf η = ω, λ = η⁺, and Row has a winning strategy in 𝔊^{T,W}_η in V. Then in V[F], for F P_Λ-generic, cardinals,
cofinalities and GCH are those of V, and G is a triangle-free graph on λ with χ(G) = λ whose subgraphs with χ ≤ ℵ1,
and whose subgraphs on < λ vertices, are countably chromatic. Hence G has **no subgraph at all (triangle-free or not)
of chromatic number exactly ℵ1**: it is a killer of η⁺, and η⁺ is not a witness for κ = ℵ1 in V[F].

*Proof.* Lemma 4.5 (preservation), Lemma 4.7 (triangle-free, small subgraphs), Theorem 7.1 (χ(G) = λ) and Lemma 4.6
(every subgraph with χ ≤ ℵ1 is countably chromatic). If Y ⊆ G had χ(Y) = ℵ1, Lemma 4.6 would give χ(Y) ≤ ℵ0. ∎

*Assembly.* The inputs of [D, §7.4] are: the local colouring facts (Theorem 3.4, used in Lemmas 4.1–4.3 and 4.7 and in
Claims 6.3, 6.6 and 6.8); fusion, supports of size η and the realisation of the answers (Lemmas 4.1–4.7 and Claim
6.8); scheduling without ♦ (Lemma 6.1); the request count, repaired by (W) (§5); and [Elc26]'s Theorem B itself, whose
§§1, 3–5 are used in the η-form above (§7). The proof of Theorem 7.1 is self-contained here.

*What is and is not assumed.* □_η is not a hypothesis of Theorem 8.1 and is not used in §§2–7. It enters only through
the candidate strategy of Proposition 8.3.

**Corollary 8.2 (fixed rows). PROVED; immediate; checked by R1 only (HOLDS).** The hypothesis of Theorem 8.1 holds if
there are rows z_a, targets T_a and commitments 𝒲_a (a < λ) in V such that every targeted dangerous pair (b, a) has
J_ba ⊆ W for some W ∈ 𝒲_b, and every assignment a ↦ (k_a < η, u_a: D_a → ω1) has a targeted match. (Row plays them
non-adaptively; no move is faulty.)

**The natural candidate.** Work in the model L[K][G] of [F] (G generic over L[K] for [F]'s forcing P adding
□_{ℵ_ω} by initial segments), with η = ℵ_ω. There GCH holds (Corollary 8.5) and ⋃G is a □_{ℵ_ω}-sequence
[F, Lemma 5.1(b)]; ρ and ρ̄ are Todorcevic's functions for it, with the properties LIT-ρ of [F, §3]. Let H = H′_0
(Definition 10.0), which is the graph H^{(ω)} of [F, Definition 9.0]. It satisfies the hypothesis (A) of
[F, Theorem 4.2] by [F, Lemma 9.1], and we let Φ: λ → ω^η be the map given by [F, Theorem 4.2] for H, built on a
partition η = ⊔_j P_j (P_j identified with ω_j) with R_j(v) = Φ(v)↾P_j. Let ψ_b: b → η (b < λ) be the injections
of [E, Lemma 8.2] for the same ρ. Row plays z_a(c, ξ) = ⟨Φ(a)(ψ_a(c)), Φ(a)(ξ)⟩ for a ≥ 1 (z_0 = ∅; ⟨·,·⟩ a pairing
ω × ω → ω), with T_a = {b < a : {b, a} ∈ H}. These are the realisation rows of [E, Lemma 8.1] with f_a = Φ(a).

**Proposition 8.3 (windows for the natural rows). PROVED modulo [F, Theorem 4.2 and its proof], [F, Lemma 9.1] and
[E, Lemma 8.2]; refereed once (G1).** For every b < λ there is 𝒲_b ⊆ [D_b]^{<η} with |𝒲_b| ≤ η, depending only on b,
such that every H-edge b < a has J_ba ⊆ W for some W ∈ 𝒲_b. So these rows, with these commitments, never make a
faulty move, whatever Opponent does.

*Proof.* For b = 0, D_0 = ∅ and 𝒲_0 = {∅}. Let b ≥ 1, and let r and r̄ range over η, the possible values of ρ(b, a)
and ρ̄(b, a). For r̄ < η let i = i(r̄) ≥ 1 be least with r̄ < ω_i; for r̄ = ρ̄(b, a) this is lev(b, a), since
ρ(b, a) ≤ 2^{ρ(b,a)} ≤ ρ̄(b, a) and ρ < ω_i ⇒ ρ̄ < ω_i [F, Lemma 4.1(iii)]. With the notation of [F, Theorem 4.2]
(ht_{j−1}(b), ξ^b_ζ the ζ-th element of pred_{j−1}(b) ∪ {b}, and the injection e^{j−1}_b of [F, Lemma 4.1(iii)])
define W_j = W_j(b, r̄) ⊆ P_j:
- W_j = P_j for j ≤ i;
- for j > i: W_j = {ht_{j−1}(b)} ∪ {ζ < ht_{j−1}(b) : ρ̄(ξ^b_ζ, b) ≤ r̄} ∪ {ζ < ht_{j−1}(b) : e^{j−1}_b(ξ^b_ζ) ∈ W_{j−1}}.

By induction |W_j| ≤ ℵ_i (|P_j| ≤ ℵ_i for j ≤ i; the second set has size ≤ |r̄| + ℵ0 by LIT-ρ(a) for ρ̄; e^{j−1}_b is
injective). Let W(b, r̄) = ⋃_j W_j, of size ≤ ℵ_i < η. Now let a > b be an H-edge with ρ̄(b, a) = r̄, and let
A = agree(Φ(a), Φ(b)).
- *A ⊆ W(b, r̄).* By induction on j, A ∩ P_j ⊆ W_j. For j ≤ i this is trivial. For j > i, the three ranges of ζ in the
  proof of [F, Theorem 4.2] (with u = b, v = a) show that an agreement ζ ∈ P_j has ζ ≤ ht_{j−1}(b), and that an
  agreement ζ < ht_{j−1}(b) either has ξ^b_ζ ∈ {ξ < b : ρ̄(ξ, b) ≤ ρ̄(b, a)} or is coherent, in which case
  e^{j−1}_b(ξ^b_ζ) ∈ A ∩ P_{j−1} ⊆ W_{j−1}.
- *The first coordinate.* By [E, Lemma 8.2], Δ = {c < b : ψ_a(c) ≠ ψ_b(c)} ⊆ Δ′(b, r) := {c < b : ρ(c, b) ≤ r} with
  r = ρ(b, a), and |Δ′(b, r)| ≤ |r| + ℵ0 < η. If (c, ξ) ∈ J_ba, then ξ ∈ A, and if moreover c ∉ Δ, then ψ_b(c) ∈ A.

So J_ba ⊆ W*(b, r, r̄) := (Δ′(b, r) ∪ ψ_b⁻¹[W(b, r̄)]) × W(b, r̄) ⊆ D_b, a set of size < η (ψ_b is injective). Put
𝒲_b = {W*(b, r, r̄) : r, r̄ < η}. ∎

**Remark 8.4. PROVED modulo [F, Theorems 4.2, 9.6] and [E, Lemmas 8.1, 8.2]; immediate from Proposition 8.3; a
writer's addition, checked by R1 only (HOLDS).**
In L[K][G], these rows, targets and commitments beat every Opponent whose replies are constant within each row.
*Proof.* No move is faulty (Proposition 8.3). Suppose that Opponent plays labels k_a and constant replies u_a ≡ c_a,
and that no targeted match occurs. For an H-edge b < a, Φ(b) ~ Φ(a) in N_η [F, Theorem 4.2], so |J_ba| < η by
[E, Lemma 8.1] (for b = 0, J_{0a} = ∅), and b ∈ T_a. No match means (k_b, c_b) ≠ (k_a, c_a) (or k_b ≠ k_a if
J_ba = ∅). So (k_a, c_a) is a proper colouring of H with η·ω1 = η colours, against χ(H) > ℵ_ω [F, Theorem 9.6]. ∎
Whether these rows beat every Opponent is the hypothesis of Theorem 8.1 for this strategy ((Q23)).

**Corollary 8.5 (conditional consistency). PROVED modulo [F, Theorem 1.1, Lemmas 5.1, 6.2]; immediate; a writer's
addition, checked by R1 only (logical form corrected).** Let S be the statement "some condition of the two-step
forcing of [F] over L forces that Row has a winning strategy in 𝔊^{T,W}_{ℵ_ω} in L[K][G]" (for example, that the rows
above beat every Opponent). If ZFC + V = L proves S, then Con(ZFC) implies Con(ZFC + GCH + "ℵ_{ω+1} is not a witness
for ℵ1"). In general, Con(ZFC + V = L + S) implies Con(ZFC + GCH + "ℵ_{ω+1} is not a witness for ℵ1").
*Proof.* Work in a model of ZFC + V = L + S (if ZFC + V = L proves S, the L of any model of ZFC is one), and let
K, G be generic for the two-step forcing, containing the condition given by S. L[K] has the cardinals and
cofinalities of L and satisfies GCH [F, Theorem 1.1, Lemma 6.2]. [F]'s forcing P is (ℵ_ω + 1)-strategically closed,
of size ℵ_{ω+1}, and preserves cardinals [F, Lemma 5.1]; so it adds no subsets of ℵ_ω, and counting nice names gives
2^κ = κ⁺ for κ ≥ ℵ_{ω+1}: L[K][G] satisfies GCH. Row has a winning strategy in 𝔊^{T,W}_{ℵ_ω} there; apply Theorem 8.1
in V = L[K][G]: V[F] is a forcing extension of L in which GCH holds and ℵ_{ω+1} has a killer. ∎

## 9. A one-way reduction of the reply layer to a label game

Throughout this section η = ℵ_ω and λ = ℵ_{ω+1}, with the games of Definitions 2.1 and 2.3. Opponent's replies take
values in ω1, and ⟨·,·⟩ also denotes a bijection ω1 × ω1 → ω1.

**Lemma 9.1 (one step). PROVED; refereed once (O1; one overclaim deleted).** Fix the history before step a, Row's z_a
and a label k, and let Pred_a(k) = {b < a : k_b = k, |J_ba| < η}. Opponent has a reply u_a with no match at a iff
there is a choice b ↦ j(b) ∈ J_ba on Pred_a(k) such that, for every coordinate j, the set {u_b(j) : j(b) = j} is not
all of ω1.

*Proof.* (⇐) Let u_a(j) be a value outside that set, and 0 at unused j. Then u_a(j(b)) ≠ u_b(j(b)) with
j(b) ∈ J_ba. (⇒) Given u_a with no match, let j(b) be a point of J_ba where u_a and u_b differ. Then u_a(j) lies
outside {u_b(j) : j(b) = j}. ∎
- So a *countable-to-one* choice always works, whatever the earlier replies were. It is **not** necessary: only the
  image must miss a value (O1's example: ℵ1 predecessors with J_ba = {j_0} and u_b(j_0) = 1 + their index; the reply
  u_a(j_0) = 0 survives).

**Theorem M (Opponent's criterion). PROVED; refereed once (O1).** Suppose that Opponent has a strategy for
(k_a, υ_a) which, at each step a, chooses a label k_a < η and a first reply υ_a: D_a → ω1 from the history and z_a
(static codes are allowed). In a play, let R = {(b, a) : b < a, |J_ba| < η, υ_b↾J_ba = υ_a↾J_ba} be the pairs the
first replies leave unseparated. If, in every play against every Row, (k_a) is sparse on R at every step (Definition
2.3), then Opponent wins 𝔊_η, and hence 𝔊^T_η and 𝔊^{T,W}_η. *Local form* (used in Corollary M.1; R1): if the earlier
replies have the form u_b = ⟨υ_b, d_b⟩ and the labelling is sparse at a on R, then the reply u_a = ⟨υ_a, d_a⟩ below
admits no (targeted) match at a.

*Proof.* Opponent replies u_a = ⟨υ_a, d_a⟩, with d_a: D_a → ω1 chosen as follows. Split the pairs (b, a) ∈ R with
k_b = k_a into Q_0 = {b : |J_ba| ≤ ℵ0} and Q_n = {b : ℵ_{n−1} < |J_ba| ≤ ℵ_n} (n ≥ 1); every b lies in one, as
|J_ba| < ℵ_ω, and sparseness gives |Q_n| ≤ ℵ_n and J_ba ≠ ∅. For b ∈ Q_0 let j(b) be any point of J_ba (countably
many points are used). For n = 1, 2, …, enumerate Q_n in type ≤ ω_n and choose j(b) ∈ J_ba outside all points used so
far: fewer than ℵ_n have been used (countably many for Q_0, ≤ ℵ_{n−1} for the Q_m with 1 ≤ m < n, < ℵ_n so far in
Q_n), while |J_ba| = ℵ_n. So each coordinate j is chosen for countably many b ∈ Q_0 and at most one other b; let
d_a(j) avoid the countably many values d_b(j) with j(b) = j (d_a(j) = 0 at unused j). Now let b < a be dangerous
with k_b = k_a. If (b, a) ∉ R, υ_b and υ_a, hence u_b and u_a, differ on J_ba. If (b, a) ∈ R, d_b and d_a differ at
j(b) ∈ J_ba. So a has no match; only sparseness at a was used, which gives the local form. Targets and commitments
only add ways for Row to lose. ∎

**Special cases. PROVED; refereed once (O1; with fixes).**
- (i) υ ≡ 0: a labelling that is sparse on all dangerous pairs wins. So, to win, Row must defeat every sparse
  labelling: a necessary condition that involves labels only (not known to be sufficient).
- (ii) (*A level criterion*; the sufficient direction only, O1.) Suppose that at each step a there is a map
  lev_a: a → ω ∖ {0} with |{b < a : lev_a(b) ≤ i}| ≤ ℵ_i for every i, and that every pair (b, a) ∈ R with k_b = k_a has
  J_ba ≠ ∅ and |J_ba| ≥ ℵ_{lev_a(b)}. Then the labelling is sparse on R: a same-label pair of R with window ≤ ℵ_n has
  lev_a(b) ≤ n. For example, lev_a(b) = lev(b, a) computed from any □_{ℵ_ω}-sequence satisfies the count, since
  |pred_i(a)| ≤ ℵ_i [F, Lemma 4.1(i)]. So with his own ρ Opponent controls the pairs of low level, and the whole
  difficulty lies in pairs of high level with small windows.
- (iii) A labelling with no same-label dangerous pair (for example 1 + c(z_a↾D_1) for a proper colouring c of N_η
  with ≤ η colours, and a private label for row 0, as in [D, Thm 8.6, Step 3]) is sparse on every R. This is the
  label layer.

**Corollary M.1 (what Row needs). PROVED; refereed once (O1); the proof is a simulation, supplied by O1.** If Row wins
𝔊_η (or 𝔊^T_η, or 𝔊^{T,W}_η), then Row wins 𝔖^υ for every first-reply rule υ. The targeted version (counting only
targeted pairs) holds for 𝔊^T_η and 𝔊^{T,W}_η, with the same proof. This is a necessary condition for a Row win; the
converse is not known ((Q23)).

*Proof.* By Remark 2.2 it suffices to treat 𝔊_η. Let σ win 𝔊_η for Row, and fix υ. In 𝔖^υ, Row runs σ on a
simulated play of 𝔊_η: he plays the row σ gives; Opponent answers k_a; Row computes υ_a and, if the labelling is
sparse at a on R^υ, the reply u_a = ⟨υ_a, d_a⟩ of the proof of Theorem M (with a fixed well-order), and adds
(k_a, u_a) to the simulated play. If sparseness held at every step, the simulated play would be a play according to σ,
so a match would occur at some step a; by the local form of Theorem M that is impossible when sparseness holds at a. So
sparseness fails at some step, and Row wins 𝔖^υ. (The games have length λ and need not be determined, so the
contrapositive "Opponent does not win" would not be enough; the simulation avoids this. O1 rejected a first proof
that used it.) ∎

So: Opponent wins with labels alone ⇒ Opponent wins 𝔖^0 ⇒ Opponent wins 𝔊_η. No implication back is known.

**Codes in the replies.** Under CH, υ_a(j) can be a code in ω1 of z_a↾S_j for a countable set S_j ⊆ D_{c+1}, where
j = (c, ξ). For such a *unary* code and j ∈ J_ba, υ_b(j) = υ_a(j) iff S_j ⊆ J_ba; so the pairs left unseparated are
those whose windows are closed under j ↦ S_j. Codes at coordinates (c, ξ) with c ≥ 1 can read the rows on countable
parts of D_1, and against the natural rows of §8 they lead to closure under *binary* maps (a SKETCH, (Q24)). The next
lemma shows that binary closure conditions are not unary; it compares closure families only, not chromatic numbers.

**Lemma 9.2 (binary is not unary). PROVED; refereed once (O1).** Let |X| ≥ ℵ_2 and let π: X × X → X be injective.
There is no family of countable sets S_ξ (ξ ∈ X) with π(ζ, ξ) ∈ S_ζ ∪ S_ξ for all ζ ≠ ξ. Hence no unary closure
system on X with countable sets S_ξ has all its closed sets π-closed.

*Proof.* Take Z ⊆ X of size ℵ1 and Y ⊆ X ∖ Z of size ℵ2. For ζ ∈ Z the values π(ζ, ξ) (ξ ∈ Y) are distinct, and only
countably many lie in S_ζ; so for each ζ ∈ Z, all but countably many ξ ∈ Y have π(ζ, ξ) ∈ S_ξ. Fewer than ℵ2 points
ξ ∈ Y are exceptional for some ζ ∈ Z, so some ξ ∈ Y has π(ζ, ξ) ∈ S_ξ for all ζ ∈ Z: that is ℵ1 distinct values in a
countable set, a contradiction. For the second claim, let cl(ξ) be the (countable) closure of {ξ}. Then
cl(ζ) ∪ cl(ξ) is closed, since unary conditions are pointwise. If every closed set were π-closed, then
π(ζ, ξ) ∈ cl(ζ) ∪ cl(ξ) for all ζ, ξ, against the first claim. ∎

## 10. The label layer at every depth

**Setting.** Work in the models L[K] and L[K][G] of [F], with ρ, <_i, ht_i, the height vectors h_v, lev, the
Lambie-Hanson–Rinot graphs G^{(i)} with their lower-neighbour sets N^{LHR,i}_β, the blocks B_n = [ω_n, ω_{n+1})
(B_0 = [0, ω_1)), bl and I_n = {i : i > n} as in [F, §§2, 9], and SCP_ω as in [F, Lemma 9.2].

**Definition 10.0.** For d < ω, **H′_d** is the graph on ℵ_{ω+1} in L[K][G] in which u < v are adjacent iff
{h_u(j), h_v(j)} ∈ G^{(j)} for every j ≥ max(1, lev(u, v) − d). (The name H′_d avoids a clash with the graphs H^{(m)}
of [F, Definition 7.0], which are different.)

H′_0 is [F]'s H^{(ω)}, and H′_{d+1} ⊆ H′_d (more coordinates are demanded), so χ(H′_d) > ℵ_ω gets stronger with d.
Every H′_d ⊆ H′_0 satisfies (A), so [F, Theorem 4.2] maps it into N_{ℵ_ω} (immediate; checked by R1). Depth was
proposed to make windows small relative to levels; windows ≤ ℵ_{lev−d} for depth d are a SKETCH ((Q22)).

**Theorem 10.1. PROVED modulo LIT-ρ ([F, §3]), relative to the proof of [F, Theorem 9.6] (the two changed steps are
checked in full); refereed once (O1: correct, with cosmetic fixes).** For every d < ω, no condition of P forces, over
L[K], a P-name ċ: ℵ_{ω+1} → ℵ_ω to be a proper colouring of H′_d. So χ(H′_d) > ℵ_ω in L[K][G].

*Proof.* Fix d and p ⊩ "ċ: ℵ_{ω+1} → ℵ_ω". Run the proof of [F, Theorem 9.6] with two changes. The new auxiliary tops
are called δ_ν, and the capture witnesses s_ν (called r there).

**Change 1: the setup.** Before the staircase, extend p to p′ ≤ p containing points β_n (n < ω) with
otp C_{β_n} = ω_{n+d}, by a direct ladder construction. Given a current top γ, put e_0 = γ + ω with
C_{γ+k+1} = {γ + k} and C_{e_0} = {γ + k : k < ω}; e_{ζ+1} = e_ζ + ω with C_{e_ζ+k+1} = {e_ζ + k} and
C_{e_{ζ+1}} = {e_ζ + k : k < ω}; and for limit ζ, e_ζ = sup_{ζ′<ζ} e_{ζ′} with C_{e_ζ} = {e_{ζ′} : ζ′ < ζ}. The
accumulation points of C_{e_ζ} are the e_{ζ″} with ζ″ < ζ a limit, where C_{e_{ζ″}} = C_{e_ζ} ∩ e_{ζ″}, so coherence
holds, and otp C_{e_ζ} = ζ ≤ ℵ_ω. Let β_n = e_{ω_{n+d}}, built from γ = the previous top, for n = 0, 1, …, and finish
with a top sup_n β_n whose ladder {β_n : n < ω} has order type ω and no accumulation points. Use p′ in place of p
throughout: in the colour sets U_n, in the staircase of [F, Lemma 9.4] (now started at (p′, γ_{p′}, 0̄)), and in the
parameter x of [F, Lemma 9.2], to which ⟨β_n : n < ω⟩ is added. Then β_n < γ_{p′} < α_0 < w_ν for all n and ν.

**Change 2: the capture step.** At a stage ν ∈ B_n whose task is a colour (0, n, k) with k ∈ U*_n, choose A, ζ, the
witness s_ν ≤ p_ν and x_ν exactly as in [F] (w_ν <_{n+1} x_ν ≤ γ_{s_ν}, h_{x_ν}↾I_n = t_ζ, s_ν ⊩ ċ(x_ν) = k). Then,
in place of "attach to get p_{ν+1} ≤ s_ν with ρ(x_ν, w_{ν+1}) = 0":
- attach [F, Lemma 5.5(a)]: s′ ≤ s_ν has top z* > γ_{s_ν} ≥ x_ν with ρ(x_ν, z*) = 0;
- extend s′ by C_{z*+j+1} = {z* + j} (j < ω), the point δ_ν = z* + ω with
  C_{δ_ν} = C_{β_n} ∪ {β_n} ∪ {z* + j : j < ω}, then C_{δ_ν+j+1} = {δ_ν + j} (j < ω), and the top
  w_{ν+1} = δ_ν + ω with C_{w_{ν+1}} = {w_ν} ∪ {δ_ν + j : j < ω}. Call the result p_{ν+1}.

This is a condition of P: C_{δ_ν} is club in δ_ν of order type ω_{n+d} + 1 + ω ≤ ℵ_ω; its accumulation points below
δ_ν are those of C_{β_n} and β_n itself, with C_{δ_ν} ∩ β_n = C_{β_n}, so coherence is inherited from p′; and
C_{w_{ν+1}} has order type ω and no accumulation points. p_{ν+1} ≤ s_ν, so p_{ν+1} ⊩ ċ(x_ν) = k. p_{ν+1} is
◁-definable from s_ν, β_n and w_ν, so it lies in M′^{(n+1)}; the definability argument at limit stages of [F] now
also uses ⟨β_n⟩ ∈ x. All other stages are as in [F].

**Computation** (ρ as in [F, §2]).
- ρ(w_ν, w_{ν+1}) = 0, since min C_{w_{ν+1}} = w_ν. So (i) of [F, Lemma 9.5] holds at capture stages (at the other
  stages the proof of [F] already gives it), and [F, Lemma 9.5](a)–(d), the heights h_α(i) = χ(i) and "α lies in
  every stable class" go through unchanged. The only use in [F, proof of Theorem 9.6] of the old equation
  ρ(x_ν, w_{ν+1}) = 0 was to bound ρ(w_ν, w_{ν+1}) for (i) (checked by O1).
- C_α ∩ x_ν = {w_{ν′} : ν′ ≤ ν} and min(C_α ∖ x_ν) = w_{ν+1}, so ρ(x_ν, α) ≥ ρ(x_ν, w_{ν+1}). Next,
  min(C_{w_{ν+1}} ∖ x_ν) = δ_ν, so ρ(x_ν, w_{ν+1}) ≥ ρ(x_ν, δ_ν) ≥ tp(C_{δ_ν} ∩ x_ν) = ω_{n+d} + 1, because
  C_{δ_ν} ∩ x_ν = C_{β_n} ∪ {β_n} (as β_n < x_ν < z*). Hence ρ(x_ν, α) ≥ ω_{n+d} and lev(x_ν, α) ≥ n + d + 1.

**Edges.** H′_d demands adjacency at the coordinates j ≥ max(1, lev(x_ν, α) − d), and lev(x_ν, α) − d ≥ n + 1, so
all of them lie in I_n. There h_{x_ν}(j) = t_ζ(j) ∈ N^{LHR,j}_{χ(j)} = N^{LHR,j}_{h_α(j)} by [F, Lemma 9.2(c)]. So
{x_ν, α} is an edge of H′_d, and the final condition r of [F, Lemma 9.5] decides this.

**A monochromatic edge.** As in [F]: some r′ ≤ r decides ċ(α) = k; k ∈ U*_n for the least n with k < ω_n; the task
(0, n, k) was handled at a stage ν ∈ B_n; and r′ ≤ p_{ν+1} ≤ s_ν forces ċ(x_ν) = k. ∎

**Remark 10.2 (vertices of small height). PROVED modulo [F, Lemma 6.3]; refereed once (O1); a variant of [F, Remark
4.3], not new.** In L[K][G], let f ∈ ∏_{i≥1} ω_{i+1} and V_f = {v : h_v(i) < f(i) for infinitely many i}. Then
χ(H′_0↾V_f) ≤ ℵ1, and the same holds for every subgraph of H′_0, such as H′_d.
*Proof.* Let c_i be a proper colouring of G^{(i)}↾f(i) with countably many colours, in L[K] [F, Lemma 6.3]; it stays
proper in L[K][G]. Colour v ∈ V_f by (I_v, ⟨c_i(h_v(i)) : i ∈ I_v⟩), where I_v = {i : h_v(i) < f(i)} is infinite: that
is 2^{ℵ0} = ℵ1 colours. If u < v is an H′_0-edge with equal colours, then I_u = I_v is infinite, so it contains
some i ≥ lev(u, v); there h_u(i), h_v(i) < f(i) are G^{(i)}-adjacent and get the same c_i-colour, a contradiction. ∎
So all of χ(H′_d) > ℵ_ω lives on vertices whose height vectors eventually dominate any given f; this is where the
top α of the proof sits (h_α(i) = χ(i), with min C^{(i)}_{χ(i)} above the thresholds).

## 11. Open questions

The numbering continues (Q1)–(Q8) of [D, §9], (Q9)–(Q16) of [E, §9] and (Q17)–(Q21) of [F, §11]. The SKETCH items of
our notes appear here, labelled; nothing in §§3–10 depends on them.
- **(Q22) (SL) in L[K] and L[K][G].** Does Row win 𝔖^0 there, or 𝔖^υ for every first-reply rule υ? By Corollary M.1
  this is necessary (not known to be sufficient) for the hypothesis of Theorem 8.1 at ℵ_ω. (SL) asks for a vertex with
  more than ℵ_n same-label dangerous predecessors with windows ≤ ℵ_n, or with a same-label dangerous predecessor with
  an empty window; by Remark 10.2 only vertices with dominating height vectors matter. It is a compactness statement
  one level above χ(N_{ℵ_ω}) > ℵ_ω ([F, Theorem D]).
  - *The balance heuristic (SKETCH, upper bounds only).* In the proofs of [F, Theorem 9.6] and Theorem 10.1, block n
    of the diagonal ladder has ℵ_{n+1} stages, and the windows of its capture edges are certified only ≤ ℵ_{n+1} (by
    the bound ℵ_{lev} of [F, Theorem 4.2] at depth 0, and by a SKETCHed bound ℵ_{lev−d} with lev = n + d + 1 at depth
    d; "exactly n + d + 1" is also a SKETCH, and a higher level only enlarges the certified window). So at the top α
    the captures with certified window ≤ ℵ_n come from the blocks < n and number ≤ ℵ_n: exactly what sparseness
    allows. Row needs an *unbalanced* configuration (κ⁺ same-label targets of one vertex with windows ≤ κ), or smaller
    true windows. This is the precise form of "one cardinal short".
- **(Q23) The reply layer** ([F, (Q19)]). Does Row win 𝔊^{T,W}_{ℵ_ω} in L[K][G], for example with the rows of
  Proposition 8.3? Does a Row win in every 𝔖^υ (or their targeted forms) give a Row win in 𝔊_η (the converse of
  Corollary M.1)? Do 𝔊_η, 𝔊^T_η and 𝔊^{T,W}_η have the same winner?
- **(Q24) Codes in the replies.** Under CH, replies at the λ coordinates (c, ξ), c ≥ 1, can code λ countable pieces
  of z_a↾D_1 (immediate). Against the rows of Proposition 8.3, such block codes let a same-label pair survive only if
  agree(Φ(a), Φ(b)) is closed under a binary map chosen by Opponent (SKETCH), a condition that is not unary (Lemma
  9.2). Does a binary block code, with a sparse labelling of the residual pairs, defeat these rows in L[K][G]?
  Opponent can also read the heights h_a off these rows (R_{i+1}(a)(ζ) is odd iff ζ ≤ ht_i(a) in [F, Theorem 4.2];
  SKETCH, elementary), so height colourings as in Remark 10.2 are available to him online.
- **(Q25) An Opponent win.** Is there a model of GCH + □_η, with (K) failing at η, where Opponent wins 𝔊_η? By Theorem
  M, sparseness in one 𝔖^υ against every Row suffices. Nothing known excludes this in L[K]; it needs a labelling that
  handles pairs of high level and small window at vertices of cofinal height.
- **(Q26) Other cofinalities (SKETCH).** In §§3–7, cf η = ω is used only for the phase indexing and the cofinality of
  tops. With phases indexed by ν < cf η, and unions of the V_ν at limit phases, the proof seems to work for every
  singular η under GCH; this is not checked. What would a Row strategy at ℵ_{ω1} look like ([F, (Q20)], [E, (Q16)])?
- **(Q27) Globalisation** ([D, (Q7), (Q8)], [E, §9]). A refutation of #1175 at ℵ1 needs one model with killers at η⁺
  for every singular strong limit η of every cofinality, and at every other successor μ ≥ ℵ1. Theorem 8.1 gives one
  η⁺ per forcing. Can such forcings be combined, with the Row strategies surviving, and with [Elc26]'s construction
  for the successors of regular cardinals ([F, (Q19)])?

## 12. Novelty (as far as we found)

- **Theorem 8.1.** We know of no earlier statement reducing a killer of a singular successor to a game; [D, §7.4]
  stated such a reduction as a SKETCH. The construction is elcontemplador's [Elc26]; §7 lists what is re-proved and
  what is new. No new literature search was made for this note; the reading recorded in [D, §10], [E, §10] and
  [F, §12] applies.
- **Theorem M, Corollary M.1, Lemma 9.1.** Statements about our own games, with elementary proofs (greedy choices, a
  simulation); new as far as we know. **Theorem 10.1** modifies the proof of [F, Theorem 9.6] (a level jump at each
  capture). **Lemma 9.2** is a Sierpiński–Kuratowski-type count; no novelty claim. **Remark 10.2** is a variant of
  [F, Remark 4.3]; not new. That is a search, not a proof of priority.

## 13. INDEPENDENT REVIEW

All referees were Claude agents (Claude Opus 5.5), run blind, read-only, without web access and without running code.
G1, G2 and O1 read our working notes, not this README; the README was written from the notes and their three reports,
with their fixes applied. **R1 then refereed this README as a whole**, with the submission text (below). The per-item
labels "refereed once/twice" count G1, G2 and O1 only; R1 re-checked every item in addition. §§9–10 follow the notes
as they stood on 1 Jan 2027 at 12:30 CET; a further round of the Opponent analysis, begun after that and not yet
refereed, is not included. The text of [Elc26] read by the notes, by G2 and by R1 is a local copy pinned to commit
79693fd. An earlier file-by-file check of it against that commit (identical git blob hashes) could not be
re-confirmed by R1 from the pinned copy; it should be treated as unconfirmed.

| Referee | Scope (numbering of this note) | Verdict |
|---|---|---|
| G1 | §§3–8 and Proposition 8.3; given the files, the list of PROVED items and seven points to attack | re-derived every PROVED item; no counterexample, no broken step. HOLDS: Fact 3.1, Lemma 3.3, Theorem 3.4, Lemmas 4.1, 4.3–4.7, 5.2–5.4, Theorem 8.1; Proposition 8.3 modulo its inputs. FIXABLE (fixed, A–D): Lemma 4.2, Lemma 6.1 (statement), Theorem 7.1, §7 |
| G2 | the same chain, independently and adversarially, with [Elc26, §§0–5] and [D, §§3, 7.4, 8.6]; written before reading any other report | every item HOLDS; **Theorem 8.1 PROVED as a conditional**; wording points M1–M5 (applied) |
| O1 | §9, Theorem 10.1 and Remark 10.2 (notes of 1 Jan 2027, about 12:22–12:28 CET); given only the files and the items | Lemma 9.1, Theorem M, Lemma 9.2 CORRECT; special cases CORRECT WITH FIXES; Corollary M.1 first proof invalid, replaced by O1's simulation; Remark 10.2 CORRECT, known; Theorem 10.1 CORRECT WITH cosmetic fixes |
| R1 | this README as a whole, with the submission text, the writer's log, the cited parts of [D], [E], [F] and [Elc26, §§1, 3–5]; without the earlier reports | **READY AFTER FIXES**; no mathematical error. HOLDS: §§3–7 and §9 line by line; Theorem 8.1 (as a conditional); Corollary 8.2; Proposition 8.3 modulo its inputs; Remark 8.4; the remark that H′_d satisfies (A); Theorem 10.1 relative to [F]; Remark 10.2. FIXABLE (fixed): Corollary 8.5 (logical form). Four required wording fixes (applied) |

**G1's fixes.** (A) Lemma 6.1 now states r*_a ≤ r*_b and the data of step b as hypotheses. (B) Lemma 4.2 is stated
for a set Y of ≤ η indices. (C) r*_a is longer than r_{ν_a}; Theorem 7.1 says why every limit member of the global
chain is a fusion; the closure-game remark is added to Lemma 4.3. (D) [Elc26, §2] and its auxiliary graph are labelled
"re-read, no error found, not used", and a sentence claiming no other use of regularity in [Elc26, §§1, 3–5] is
corrected. G1 confirmed that (L3′) is needed and preserved; Corollary 8.5 now cites [F] for the model.

**G2's checks and points.** G2 checked that Row's strategy is used only in V, on one V-play; that only the
g-equalities on Ξ_b are used (5.3(iii)); Claims 6.2–6.8 (the split at ζ, (T2) at phase boundaries, F^v_ξ depending on
v(ξ)); that old tops are never reused as t_i; Lemma 4.6 for all g in V[F]; the Knaster argument; and where cf η = ω is
used (tops of cofinality ω, hence (L3′); ω phases; the ω-sequence in the phase split). Points applied: M1 (Lemma 4.2), M2 (Claim 6.3, prescribed value 1 at
unused steps), M3 (Theorem 7.1, r*_{a−1} listed once, strictly increasing lengths), M4 (row 0, Remark 2.2), M5 (Lemma
5.3(ii), s′ decides that t is a top).

**O1's fixes.** A side claim of Lemma 9.1 ("countable-to-one is necessary") was wrong and is deleted (O1's example
follows the lemma). The special cases need a private label for row 0; the level criterion is stated in its
sufficient direction only. Corollary M.1 was first argued by contrapositive, which fails since a game of length λ need
not be determined; O1's simulation replaces it, and the targeted version is stated. Lemma 9.2 compares closure
families, not chromatic numbers, and "block codes realise an injective binary map" is a SKETCH ((Q24)). Theorem 10.1:
a clash of letters (now δ_ν), and p′ in x and in the U_n. O1 checked the new condition, the walk, that nothing else in
[F, Theorem 9.6] used ρ(x_ν, w_{ν+1}) = 0, the β_n, membership in M′^{(n+1)} and the coordinates I_n; "level exactly
n + d + 1" stays a SKETCH ((Q22)).

**R1's verdict and fixes.** READY AFTER FIXES; no mathematical error found. Required, all applied: (1) the hypothesis
of Theorem 8.1 had been called "open in every model", which contradicts its failure wherever (K) holds; it is now "not
known to hold in any model; it fails wherever (K) holds at η" (claim, §1.3, submission). (2) Corollary M.1 had been
said to turn Row's task into one about labels; it gives a necessary condition only: a Row win requires a Row win in
the label game 𝔖^υ for every υ, the converse being unknown (§§1.2, 9, submission). (3) Corollary 8.5 derived
Con(ZFC) ⇒ Con(…) from a hypothesis about L; it now reads "if ZFC + V = L proves S, then Con(ZFC) ⇒ Con(…); in general
Con(ZFC + V = L + S) ⇒ Con(…)", labelled PROVED modulo [F] (§§1.1, 8, submission). (4) Our graphs H^{(d)} clashed with
[F]'s H^{(m)} of [F, Definition 7.0]; they are renamed H′_d throughout. Optional points applied: "no targeted match"
in Lemma 6.1 and Theorem 7.1; "conditional route" and "one-way" in the title and §9; "for a killer of η⁺ by this
route" (§1.2); the empty-window clause in the descriptions of (SL); the Ben-David–Magidor case marked conditional;
SKETCH items "stated only in §11, with pointers elsewhere"; the quantifiers of Theorem M made explicit and its local
form stated; Remark 8.4 labelled PROVED modulo its inputs; "two changed steps" in Theorem 10.1, whose statement now
puts the forcing statement over L[K]; the [Elc26] hash check marked unconfirmed; in the submission, Jensen added to
the credits, and Remark 8.4 and Corollary 8.5 marked as writer's additions.

**Writer's changes, not refereed by G1, G2 or O1.** Definitions gathered in §2, with Remark 2.2 and the facts after
Definition 2.3 spelled out; renumbering; Ξ_b, ℋ_i, Z_n and s_ν rename clashing symbols; Definition 2.3 says that a
first-reply rule reads rows and labels up to the current step; Proposition 8.3 cites its inputs by number; Remark 8.4
and Corollary 8.5 written out; the construction of p′ in Theorem 10.1 written out; the remark that H′_d satisfies (A).
R1 checked all of them: Remark 8.4, the construction of p′ and the remark on (A) HOLD; Corollary 8.5 is restated as
above. These are AI reviews; **no human has checked this package.**

## 14. Authorship and AI disclosure (WHAT IS MINE)

The results and proofs labelled as ours were found and written by Claude agents (Anthropic: Claude Opus 5.5) in
Claude Code. Nacho Mascort directed the work. The referees were Claude agents (§13). An idea note by a Claude agent on
another Anthropic model (Claude Fable) proposed χ(H′_1) as a test and first stated the level criterion of Theorem
M(ii); both were then checked by Opus agents (Theorem 10.1 settles the test), and everything reproduced here was
written and refereed by Opus agents. **No human has verified any of it.**
- **Ours:** the games 𝔊^T_η, 𝔊^{T,W}_η and 𝔖; Theorem 8.1 as a theorem, with the new parts listed in §7; Corollary
  8.2, Proposition 8.3, Remark 8.4, Corollary 8.5; Lemma 9.1, Theorem M, Corollary M.1 (its simulation proof is the
  referee O1's), Lemma 9.2; Theorem 10.1. The fixes of §13 are the referees'.
- **elcontemplador's [Elc26]:** the construction that §§3–7 re-prove at a singular width (graph order with tops,
  records and marks; local colouring facts; column forcing and bookkeeping; classification of requests; the trial with
  histories, limits and realisation; the lower-bound mechanism with labels and replies). Our text is a re-proof, not a
  copy.
- **Not ours:** Todorcevic's ρ and ρ̄ [To87]; the Lambie-Hanson–Rinot graphs [LHR17]; the results of [D], [E], [F]
  used here, with everything credited there (Yu, Lopez, DotCSV, elcontemplador, Land, Beltran, Komjáth, Seijo, Wang,
  Rinot, Eskew–Hayut, Ben-David–Magidor, Shelah, Jensen); standard forcing facts.

## 15. How to check, and scope

**What to check first.** Definition 2.4 and (L3′) (why "no top" is needed at cofinality ω; preserved by Fact 3.1(c),
Lemma 4.3 and the trial). Theorem 3.4(a), case "β a top or a record" (the intervals [σ_ν, t_ν + 1); (L1), (L2) at
the σ_ν). Lemma 4.3 (the fusion point is a blank or a mark). Lemma 5.2 (≤ η requests; η^ω = λ without commitments).
Lemma 6.1 (|Π_n| ≤ μ_n⁺ = |Φ_n|; (T2) at phase boundaries; Claim 6.6, at most k + 2 new odd values; Claim 6.7; the
final contradiction). Theorem 7.1 (the strategy is used only in V; fusions at every limit of the global chain).
Theorem M (on Q_n, |J_ba| = ℵ_n exactly). Corollary M.1 (the simulation). Theorem 10.1 (tp(C_{δ_ν} ∩ x_ν) =
ω_{n+d} + 1; no other use of ρ(x_ν, w_{ν+1}) = 0). Smallest case: η = ℵ_ω, μ_n = ℵ_{n+1}, Φ_n = [ℵ_{n+1}, ℵ_{n+2})
(Φ_0 = [0, ℵ_2)).

**Scope.**
- **ZFC + GCH, η singular of cofinality ω:** §§3–8; Theorem 8.1 is conditional on a Row strategy in V.
- **The games at η = ℵ_ω:** §9 (Lemma 9.2 is a ZFC lemma about sets).
- **In L[K][G] of [F] (from Con(ZFC)):** Proposition 8.3, Remark 8.4 (modulo the cited inputs), Theorem 10.1, Remark
  10.2. Corollary 8.5 is conditional on a statement S about L: Con(ZFC + V = L + S) ⇒ Con(ZFC + GCH + "ℵ_{ω+1} is not
  a witness for ℵ1"), and Con(ZFC) suffices if ZFC + V = L proves S.
- **Sketch only:** the SKETCH items of (Q22), (Q24), (Q26). **Left out, though in our notes:** a referee report on an
  idea note, items marked as hopes, and Opponent-side heuristics beyond §11.
- No Lean formalisation. No human check. **Nothing here settles #1175.**

## References

- [Bu99] Some of Paul's favorite problems, booklet circulated at the conference "Paul Erdős and his mathematics",
  Budapest, July 1999, item 7.92.
- [D] Our second follow-up: "Erdős Problem #1175, partial results (second follow-up to uepndq): the
  singular-successor case at κ = ℵ1, reductions and obstructions", EPAD submission zkbsha,
  https://github.com/NachoSEO/erdos-results/tree/main/p1175d.
- [E] Our third follow-up: "Erdős Problem #1175, partial results (third follow-up to uepndq): reflection for
  Prikry-type forcings, the column spectrum, a first step in L, and obstructions to hosts at κ = ℵ1", EPAD submission
  92uv72, https://github.com/NachoSEO/erdos-results/tree/main/p1175e.
- [F] Our fourth follow-up: "Erdős Problem #1175, fourth follow-up: the consistency of ¬(K) — chromatic numbers of
  small-agreement graphs at ℵ_ω under GCH", EPAD submission dzzqeq,
  https://github.com/NachoSEO/erdos-results/tree/main/p1175f.
- [Elc26] elcontemplador (with OpenAI Codex), Chromatic gaps with a fixed countable bound, research draft,
  31 Dec 2026, github.com/elcontemplador/erdos-1175-chromatic-gaps, commit 79693fd.
- [LHR17] C. Lambie-Hanson, A. Rinot, Reflection on the coloring and chromatic numbers, arXiv:1708.06929;
  Combinatorica 39 (2019), 165–214.
- [To87] S. Todorcevic, Partitioning pairs of countable ordinals, Acta Math. 159 (1987), 261–294.
- Our earlier work: EPAD uepndq (DOI 10.5281/zenodo.25843110; github.com/NachoSEO/erdos-1175-shift-graphs).
- Formal Conjectures: `FormalConjectures/ErdosProblems/1175.lean`.

## License

- **Text** (this README): MIT License, Copyright (c) 2026 Nacho Mascort. See [`LICENSE`](LICENSE).
- **Code:** there is no code in this package.
- **Formal Conjectures excerpt** (the quoted `erdos_1175` statement): Copyright 2026 The Formal Conjectures Authors,
  Apache License 2.0.
