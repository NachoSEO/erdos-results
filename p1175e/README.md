# Erdős Problem #1175, partial results (third follow-up to uepndq): reflection for Prikry-type forcings, the column spectrum, a first step in L, and obstructions to hosts at κ = ℵ1

**Author:** Nacho Mascort (with Claude, Anthropic).

**Claim: partial. This does NOT settle #1175.** The open case is still η⁺ for η a singular **strong limit** of any
cofinality (for example ℵ_{ω+1}, ℵ_{ω1+1}, ℵ_{ω2+1} under GCH; ℶ_ω⁺ in every model), as in our second follow-up [D].
Our tools address cofinality ω (through Lemma P″ of [D]) and cofinality ω1 (§4); higher cofinalities are open.
Nothing here decides it, in ZFC or in any model. What this note adds is a transfer tool for the cofinality-ω1 case, a
necessary condition on every host in a GCH model, a first step in L, and several proofs that natural ways of building
a host cannot work.

This note follows our submissions uepndq (shift graphs; DOI
[10.5281/zenodo.25843110](https://doi.org/10.5281/zenodo.25843110)), mqun6j (Sierpiński graphs, Theorem F; Lean
follow-up 33786h) and [D], "Erdős Problem #1175, partial results (second follow-up to uepndq): the singular-successor
case at κ = ℵ1, reductions and obstructions". Results of [D] are cited by number, for example [D, Thm 7.6]
(Lemma P″). Notation is that of [D, §3]; §3 repeats what we use.

Every result is labelled **PROVED**, **PROVED modulo X** or **SKETCH**. Results we did not find are credited where
they are stated. Where a referee called a result known or routine, the text says so next to the result.

**Results.**
- **Reflection for Prikry-type forcings (§4; from large cardinals).**
  - Lemma 4.1 (PROVED; a variant of standard reduction arguments, **not claimed as new**). Let j: V → M be definable,
    with critical point above ω1, and let P ∈ M preserve ω1. Suppose a partial map π from j(P) to P in M satisfies
    π(j(q)) = q and Kunen's reduction condition. Then "M ⊨ ⊩_P j(H) has no subgraph of chromatic number ℵ1"
    implies the same for H in V^P, for graphs H of any size.
  - Theorem 4.2 (PROVED). Let P_κ be Magidor's forcing to cofinality ω1, with o(κ) ≥ ω1 + 1 and W = U(κ, ω1).
    If H stays C1 after the small Magidor forcings P_α for W-almost all α, it stays C1 after P_κ. χ(H) = κ⁺ is kept
    when V(H) = κ⁺ and χ(H) > κ. Propositions 4.3–4.4 are the Prikry and Lévy-collapse instances. The versions with
    interleaved collapses and Radin forcing are a SKETCH (4.5).
  - Proposition 4.6 and Corollary 4.7 (PROVED). For H on κ⁺ with χ(H) = κ⁺, and 2^α = α⁺ for W-almost all α, the
    hypothesis of 4.2 already contains, for W-almost all α, a killer of α⁺ in V^{P_α}, where α is a singular strong
    limit of cofinality ω1. So the cofinality-ω1 case now lives in the small Magidor forcings. The converse of 4.2
    is a SKETCH (4.8).
- **The column spectrum (§5).**
  - Lemmas 5.1–5.4 (PROVED, ZFC; routine or known). Gaps in the set of chromatic numbers of subgraphs propagate
    upward through the Erdős–Hajnal graphs EH(θ, σ). Lemma 5.3 is Komjáth 2002, Thm 4. Lemma 5.4 is the σ-form of
    Yu/Lopez and [D, Thm 5.3].
  - Theorem 5.5 (PROVED, GCH; new in this form, an easy corollary). In a C1 graph, the least uncountable chromatic
    number of a subgraph is θ⁺ with θ regular uncountable and χ(EH(θ, ω)) = θ⁺, or an inaccessible ρ with
    χ(EH(ρ, ω)) ≥ ρ.
  - Corollaries 5.6–5.7 (PROVED, in the Eskew–Hayut model from a huge cardinal). There, no C1 graph has χ in
    [ℵ1, ℵ_{ω+1}], every killer of μ ≤ ℵ_{ω+1} is flat, and all μ ∈ [ℵ2, ℵ_{ω+1}] are witnesses for ℵ1 iff no flat
    graph has χ = ℵ2. Eskew–Hayut's own Foreman–Laver-type corollary is the direct ancestor of 5.6(b).
  - Corollary 5.8, Lemma 5.9 and Corollary 5.10 (PROVED; standard or routine). Ultrafilter widths; a κ-c.c. forcing
    of size κ cannot make κ measurable over a C_κ graph with χ = κ⁺ ≤ 2^κ.
- **In L (§6).**
  - Proposition 6.1 and Corollary 6.2 (PROVED; **known in substance**: Shelah, Sh:347 Thm 4.1, plus a routine
    induction). In L, every graph of size < ℵ_{ω2} with χ ≥ ℵ1 has a subgraph of chromatic number exactly ℵ1. So
    killers of size < ℵ_{ω2} are flat.
  - Theorem 6.3 (PROVED; new as far as we found <!-- NOVELTY -->, after searching [Ko92], [EsHa24], [LHR17], [Ri13],
    [Sh:347] and the web; see §6). If, for 2 ≤ k ≤ n + 1, 2^{ℵ_{k−1}} = ℵ_k and E^{ω_k}_ω has a non-reflecting
    stationary subset, then χ(A(ω_k, ω)) ≥ ℵ1 for all 1 ≤ k ≤ n + 1. In L, χ(A(ω_n, ω)) = ℵ1 for every n ≥ 1. This
    extends [D, Prop 8.8.2] (the ω2 case, from □_{ω1}), with a non-reflecting stationary set in place of □ and no
    walks on ordinals.
  - Lemma 6.7 (PROVED; checked by its author and by referee P2 only) is the same ♦ lifting without the tree.
    Corollary 6.8 (PROVED): χ(A(ω_{n+1}, ω_n)) ≥ ℵ1 in L.
  - What it does not give (end of §6): anything at the singular width ℵ_ω. A failure of (K) needs χ(A(ℵ_ω, ν)) unbounded
    below ℵ_ω, and even χ(A(ℵ_ω, ν)) ≥ ℵ1 for a single ν < ℵ_ω is open in L.
- **Obstructions to constructing a host (§7; ZFC, or from a measurable).**
  - Proposition 7.1 (PROVED; new as far as found). Suppose a column mechanism lets the colour of u depend on f only
    through f↾(u+1), or through a lookahead f↾β(u) with β(u) < u + ω1. If it gives a countable column for every
    f: V(H) → ω1, then χ(H) ≤ ℵ0.
  - Theorem 7.6 (PROVED, ZFC; new), for the standard join rule. A tree-of-attempts graph closed under unions of short
    chains and under the joins (J_0), (J_η) that the lower bound of Theorem 7.3 uses is never C1, for every η ≥ ℵ1, of
    any cofinality. Restricted join rules are open (Q15).
  - Lemma 7.7, Theorem 7.8 and Propositions 7.9–7.11 (PROVED; 7.7 routine, 7.9(a) folklore, 7.8 a reduction, 7.11 a
    reformulation).
    Resurrecting measurability (Kunen's tree, Add(κ, λ), strategically closed quotients) leaves the matrix property
    refuted in the model before the resurrection, and gap failures must already be present there (7.10).
  - Proposition 7.12 (PROVED). Requiring C1 after small singularising forcings at U-almost all α < κ already
    contains killers at the α⁺. It is not a weaker target.
- **The row game 𝔊_η of [D, §7.4] (§8).**
  - Lemma 8.1 (PROVED modulo CI_η) and Lemma 8.2 (□_η ⇒ CI_η; PROVED modulo Todorcevic's ρ-characterisation of
    □_η). Under CI_η and GCH, Opponent wins with labels alone iff χ(N_η) ≤ η (Corollary 8.3). So the label layer
    of the game is exactly the question χ(N_η) ≤ η, the weak form of (K), which asks for χ(N_η) < η.
  - Proposition 8.4 (PROVED; routine, after the first proof at limits of measurables, [D, Cor 8.7.1]). If some
    κ ≤ η is ω1-strongly compact, Opponent wins with labels alone. So Row's win is not a theorem of ZFC + GCH,
    relative to a supercompact.
- **§9** says where #1175 stands after this note and adds open questions (Q9)–(Q16) to those of [D, §9].

## 1. Statement worked on

Formal Conjectures, `FormalConjectures/ErdosProblems/1175.lean`, main statement, tagged `research open`:

```lean
theorem erdos_1175 :
    ∀ (κ : Cardinal), ℵ₀ < κ →
      ∃ (μ : Cardinal),
        ∀ (V : Type*) (G : SimpleGraph V), G.chromaticCardinal = μ →
          ∃ (H : G.Subgraph), H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ
```

In words (Erdős–Hajnal, [Bu99, item 7.92]): for every uncountable κ, is there a μ such that every graph of chromatic
number exactly μ has a triangle-free subgraph of chromatic number exactly κ? Subgraphs need not be induced. Such a μ
is a **witness** for κ. Here κ = ℵ1 throughout.

## 2. State of the art (credits)

Everything in [D, §2] stands: the ground results at ℵ1 and ℵ2 (Land; Beltran; Komjáth; Seijo; Wang), DotCSV's
positive consistency result (rrzjvv, with the scope stated there), elcontemplador's model M [Elc26], Yu and Lopez on
singular targets, Rinot's ladder graph [Ri15], and our Theorem F. [D, §4] has the map at κ = ℵ1. Here we list only what is
new to this note, or what this note uses in a new way.

**Eskew–Hayut**, "Dense ideals" [EsHa24], arXiv:2410.14359 v1. Our referee B checked the statements below in the TeX
source.
- **Main Theorem** (label `thm:dense-ideals-everywhere`). Let θ be huge. There is an Easton-support iteration P_θ of
  length θ such that, in V^{P_θ}:
  - θ remains inaccessible;
  - there is a stationary set of measurable cardinals below θ;
  - V_θ satisfies: for every regular μ there is a normal ideal I on μ⁺ with P(μ⁺)/I ≅ B(Col(μ, μ⁺)).
- So their model is **V_θ computed in the generic extension**, a set model of ZFC that has measurable cardinals above
  ℵ_ω. We call it **the Eskew–Hayut model**. It satisfies GCH below ℵ_ω by their Proposition `gch`. Referee B adds
  [PROVED] that it satisfies full GCH: apply `gch` to the ideal on ν⁺⁺ with μ = α = ν⁺. Nothing here needs more than
  GCH below ℵ_ω.
- **Graph theorem** (subsection "Graph colorings", unlabelled, right after their Erdős–Hajnal theorem). In that model,
  χ(EH(ω_m, ω_n)) = ω_{n+1} for all n ≤ m < ω. The upper bound colours f by its class modulo a uniform ultrafilter
  from their Theorem `up_sizes`; the lower bound is the Erdős–Hajnal theorem under GCH.
- **Their Foreman–Laver-type corollary** (same subsection). For all k, m, n with n ≤ m, every graph with ω_{m+k}
  vertices and χ = ω_m has an **induced** subgraph with ω_{n+k} vertices and χ = ω_n. The proof is the
  EH-homomorphism argument with sizes. It is the direct ancestor of our Corollary 5.6(b).
- They state that Komjáth [Ko92] showed χ(EH(ω2, ω)) to be independent of ZFC + GCH, and that their computation
  addresses Todorcevic's BSL 2011 Problem 8.17 [To11]. We have not read Todorcevic's survey. One of our sessions read
  [Ko92] only in the OCR text layer of a scan; nothing below depends on it.

**Shelah, [Sh:347]**, checked by referee B at the scan of the published version (pp. 361–371).
- **Thm 4.1** (p. 368, §4 "Non-spanned subgraphs"), verbatim: "(V = L) If G is a graph on λ = cf(λ) > ω with
  Chr(G) ≥ θ ≥ ω and, for every α < λ we have Chr(G↾α) < θ, then there exists a subgraph G′ of G with
  Chr(G′) = θ." The subgraph need not be induced, which is the sense #1175 needs. There is no restriction on λ
  beyond regularity.
- **§5** credits Foreman–Laver [FL88]: from an almost huge cardinal, Con(GCH + every graph of size and chromatic number
  ℵ2 has a subgraph of size and chromatic number ℵ1). ([FL88] itself assumes a huge cardinal, according to its
  zbMATH review; we have not read it.)
- **Thm 5.2**, in the Ben-David–Magidor model [BDM86] of its Lemma 5.1 (from a supercompact): "if 0 < n < ω, G is a graph such
  that every subgraph of G of power less than ℵ_ω has chromatic number not exceeding ℵ_n, then Chr(G) ≤ ℵ_n."
  - This is stronger than the form that [D, Cor 8.8.1(b)] quoted through Komjáth's problem list [Ko24]. So
    [D, Cor 8.8.1(b)] now rests on the source (with [D, Lemma 8.5(c)] and n = 1).
  - Referee B adds [PROVED]: in that model every graph with χ > ℵ1 has a subgraph of size < ℵ_ω with χ > ℵ1 (Thm 5.2
    with n = 1, contrapositive). So every C1 graph with χ > ℵ1 there contains one of size < ℵ_ω.

**Komjáth, [Ko02]** "Subgraph chromatic number".
- Thm 4: every singular member of the set of chromatic numbers of subgraphs of X is a limit point of that set. This
  is our Lemma 5.3.
- Its introduction reports Shelah's bound in L: |X| < κ^{+κ} and Chr(X) > κ give an induced subgraph of chromatic
  number κ. (Lead found by a referee of [D].)

**Magidor forcing** [Ma78]. We use the definition in Benhamou–Gitik [BG], arXiv:2009.12775 (v3), Definitions 2.1–2.2
and Remark 2.3. They "follow the description of Magidor forcing as presented in" Gitik's Handbook chapter [Gi10].
Referee A checked our instance against [BG], clause by clause. Neither we nor referee A read [Gi10] or [Ma78]
directly.

**Kunen.** [Ku80, Ch. VII §7]: reductions and the criterion for complete embeddings. [Ku78]: a homogeneous κ-Suslin
tree whose forcing resurrects measurability (the "Kunen trick").

**Standard facts cited, not re-proved here.** Lévy–Solovay [LS67] (small forcing preserves measurability and, by the
same argument, strong compactness); Magidor forcing preserves cardinals and makes κ a singular strong limit of cofinality ω1 [Ma78];
Prikry forcing [Pr70]; □ gives non-reflecting stationary sets [Je72]; diamonds at successors [Sh:922]; Todorcevic's
ρ-functions [To07]; Ketonen's characterisation of strong compactness [Ke72]; ω1-strongly compact cardinals [BM14];
coherent guiding generics [Cu92].

## 3. Notation

- **Graphs.** Graphs are simple, "subgraph" means a not necessarily induced subgraph, and χ is the chromatic number.
- **Columns.** For f: V(H) → X, the column graph is H_f = (V(H), {uv ∈ E(H) : f(u) ≠ f(v)}). A *countable column*
  of f is a proper colouring of H_f by ω colours.
- **C_θ and C1.** H is **C_θ** if every f: V(H) → θ has a countable column, that is, χ(H_f) ≤ ℵ0. **C1** means
  C_{ω1}. By [D, Fact 3.1(b)], H is C1 iff no subgraph of H has chromatic number exactly ℵ1. C1 is inherited by
  subgraphs.
- **Host.** A *host at κ* is a graph on κ⁺ with χ = κ⁺ that is C1.
- **Killer.** A *killer* of μ is a graph with χ = μ and no triangle-free subgraph of chromatic number exactly ℵ1. So μ
  is a witness for ℵ1 iff μ has no killer. A C1 graph with χ = μ ≠ ℵ1 is a killer of μ [D, Fact 3.1(c)].
- **Flat.** G is *flat* if every triangle-free subgraph of G is countably chromatic. A flat graph with χ = μ ≥ ℵ1 is
  a killer of μ. **(G1) at μ** is the statement "no flat graph has χ = μ" [D, §7.3].
- **Spectrum.** Spec(G) is the set of chromatic numbers of subgraphs of G.
- **EH(θ, σ)** is the graph on all functions θ → σ in which f ~ g iff |{ξ : f(ξ) = g(ξ)}| < θ.
- **A(μ, ν)** is the graph on all functions μ → ω in which f ~ g iff f ≠ g and they agree on fewer than ν points. So
  A(μ, μ) = EH(μ, ω). For η singular, N_η = ⋃_{ν<η} A(η, ν) = EH(η, ω).
- **(K) at η** (η a singular strong limit): sup_{ν<η} χ(A(η, ν)) < η. It is equivalent to χ(N_η) < η
  [D, Thm 8.6].
- **Ordinals.** E^λ_ρ = {δ < λ : cf δ = ρ}. A stationary S ⊆ λ *does not reflect* if S ∩ α is nonstationary in α
  for every α < λ of uncountable cofinality.
- **Measures.** U⃗ = ⟨U(α, ζ) : α ≤ κ, ζ < o(α)⟩ is a coherent sequence of normal measures (Mitchell). "For
  W-almost all α" means "for a set of α in W".

## 4. Reflection for Prikry-type forcings

In [D], Lemma P′ (6.6) and Lemma P″ (7.6) carry C1 through Prikry forcing, with or without collapses, by indexing
colourings by the stem length: countably many levels. For Magidor forcing to cofinality ω1 the same indexing uses
ℵ1 levels, which is why [D, (Q7)] was open. Lemma 4.1 avoids the indexing. It transfers C1 from an ultrapower to V.

### 4.1 The abstract lemma

**Lemma 4.1 (abstract reflection). PROVED.** Let j: V → M be an elementary embedding into a transitive class M,
definable in V (for example an ultrapower), with critical point κ > ω1. So j(ω1) = ω1 and ω1^M = ω1.
- **(R0)** Let P ∈ M be a forcing notion, with its order in M, that preserves ω1 in V.

Suppose that in M there is a partial map π from j(P) to P such that:
- **(R1)** for every q ∈ P, j(q) ∈ dom π and π(j(q)) = q;
- **(R2)** for every r ∈ dom π and q ∈ P: if π(r) and q are compatible in P, then r and j(q) are compatible in j(P).

Let H ∈ V be a graph, on any vertex set, such that M ⊨ "⊩_P j(H) is C1". Then ⊩_P "H is C1" in V.

*Proof.*
1. **G is M-generic.** Let G be V-generic for P. Since (P, ≤) ∈ M and M is transitive, "D is dense" is absolute, so
   every dense D ⊆ P with D ∈ M is dense in V, and G meets it. P-names of M are P-names of V, and evaluation is
   absolute, so M[G] ⊆ V[G]. (The forcing theorem for the class M uses that j, hence M, is definable in V.) An
   ordinal countable in M[G] is countable in V[G], so ω1^{M[G]} ≤ ω1^{V[G]} = ω1^V, since P preserves ω1.
   Conversely, every α < ω1 is countable in M, since ω1^M = ω1, hence countable in M[G]; so ω1^{M[G]} ≥ ω1. So
   ω1^{M[G]} = ω1. This is the only use of (R0)'s ω1-preservation.
2. **Names.** In V[G], let f: V(H) → ω1, and let ḟ ∈ V be a name with ⊩ ḟ: V(H) → ω̌1. For u ∈ V(H) let
   D_u = {q ∈ P : q decides ḟ(u)}, and let val_u(q) be the value decided. D_u is dense, so G ∩ D_u ≠ ∅, and
   f(u) = val_u(q) for every q ∈ G ∩ D_u. Put D = ⟨D_u : u ∈ V(H)⟩ and val = ⟨val_u : u ∈ V(H)⟩; both lie in V. Fix
   a well-order ◁ of j(P) in M.
3. **The map F ∈ M[G].** For x ∈ V(j(H)) = j(V(H)), let R_x = {r ∈ j(D)_x ∩ dom π : π(r) ∈ G}. If R_x ≠ ∅, let r_x
   be its ◁-least element and F(x) = j(val)_x(r_x); otherwise F(x) = 0. F is defined in M[G] from j(D), j(val), π,
   ◁ and G, so F ∈ M[G]. By elementarity j(val)_x(r) < j(ω1) = ω1, so F: V(j(H)) → ω1.
4. **F(j(u)) = f(u).** Fix u and q ∈ G ∩ D_u. By (R1), j(q) ∈ dom π and π(j(q)) = q ∈ G. Also
   j(q) ∈ j(D_u) = j(D)_{j(u)}. So R_{j(u)} ≠ ∅; let r = r_{j(u)}. Since π(r) ∈ G and q ∈ G, they are compatible in
   P, so by (R2) r and j(q) are compatible in j(P). By elementarity, applied to "every q′ ∈ D_u forces
   ḟ(u) = val_u(q′)", M ⊨ "r ⊩_{j(P)} j(ḟ)(j(u)) = j(val_u)(r)" and M ⊨ "j(q) ⊩_{j(P)} j(ḟ)(j(u)) = val_u(q)",
   since val_u(q) < ω1 < κ is fixed by j. A common extension in M forces both, so j(val_u)(r) = val_u(q). Hence
   F(j(u)) = f(u).
   - Only the identities j(D)_{j(u)} = j(D_u) and j(val)_{j(u)} = j(val_u) are used; they are elementarity at u.
     Neither j↾V(H) ∈ M nor any property of F off j″V(H) is needed. The chosen r may lie outside j″P; (R2) supplies
     the common extension with j(q).
5. **Colouring.** M ⊨ "⊩_P j(H) is C1", so by the maximum principle in M there is ė ∈ M forced to be a proper
   colouring of j(H)_Ḟ by ω colours. Let e = ė^G ∈ M[G], and put c = e∘(j↾V(H)) ∈ V[G]. If uv ∈ E(H) and
   f(u) ≠ f(v), then j(u)j(v) ∈ E(j(H)) by elementarity and F(j(u)) ≠ F(j(v)) by step 4, so e(j(u)) ≠ e(j(v)). So c
   properly colours H_f with ω colours.
6. Since f was arbitrary, H is C1 in V[G]. ∎

**Credit and remarks.**
- **Not claimed as new.** Referee A: "I know no published statement in this abstract form. Its ingredients are
  standard."
  - (R1) and (R2) say that π is a *reduction map* in the sense of Kunen's criterion for complete embeddings
    [Ku80, Ch. VII §7] (p is a reduction of r to P if every q compatible with p has i(q) compatible with r), for
    i = j↾P. The differences: reductions are required only on dom π ⊇ j″P, and π is computed inside M although
    j↾P ∉ M.
  - Step 4 is the usual argument that decisions made through reductions are consistent.
  - The overall pattern, Łoś at κ plus a transfer from the P_κ-extension of M to V^{P_κ}, is common in the
    Prikry/Magidor/Radin literature. It is usually done by lifting j, or through the factorisation
    j(P_κ) ≅ P_κ × Q and the Prikry property of Q ([Gi10]; Cummings–Woodin).
  - So we present Lemma 4.1 as a variant of these standard reduction arguments. It is not Silver-style: there is no
    master condition and no lifting of j.
- No decision level, stem count or lower-part generic is used.
- The vertex set of H is arbitrary, so the lemma applies to hosts at κ and at larger cardinals alike.
- It needs j(H) to be C1 in M[G], not in an extension of M by j(P).
- The proof works verbatim for "every f: V(H) → θ has a countable column" with θ < κ, since j(θ) = θ (referee A).
- **Triangle-free variant (SKETCH, not claimed).** For "every triangle-free subgraph of H_f is countably chromatic" one
  must also decide the edges of a name Ẏ. Showing that the transferred graph is triangle-free and lies in j(H)_F
  needs the deciders of up to three edges to be jointly compatible:
  - **(R2_fin)** if π(r_1), …, π(r_n) have a common extension in P, then r_1, …, r_n have one in j(P).
  - (R2) does not obviously give (R2_fin). Referee A notes that (R2_fin) holds in the instances 4.2–4.4. We have not
    written out the triangle-free variant.

### 4.2 Magidor forcing to cofinality ω1

**Setting.** Let U⃗ be a coherent sequence of normal measures with o(κ) ≥ ω1 + 1. For α ≤ κ with o(α) ≥ ω1, P_α is
Magidor's forcing at α built from U⃗↾α and the ω1 top measures ⟨U(α, ζ) : ζ < ω1⟩. In particular, **P_κ is defined in
V from the truncated sequence, with o(κ) := ω1.** We use the definition of [BG, Defs 2.1–2.2], which follows [Gi10]:
- **Conditions.** p = ⟨t_1, …, t_n, ⟨α, A⟩⟩ where α_1 < … < α_n < α, t_i = α_i if o(α_i) = 0, and t_i = ⟨α_i, A_i⟩
  otherwise. Here A_i ∈ ⋂_{ζ<o(α_i)} U(α_i, ζ) with min A_i > α_{i−1}, and A ∈ ⋂_{ζ<ω1} U(α, ζ) with min A > α_n. We
  write A_i = ∅ when o(α_i) = 0.
- **Order.** q ≤ p iff q has all the points of p, the sets of q at the points of p shrink (the top set included), and
  every new point β of q with α_{i−1} < β < α_i (for i = 1: β < α_1; for i = n + 1: α_n < β < α, with A_{n+1} := A
  and o(α) := ω1) satisfies β ∈ A_i, o(β) < o(α_i), and has its q-set ⊆ A_i ∩ β.
- There are no further coherence clauses. [BG, Remark 2.3] notes that even the o-clause holds on a dense set. If a
  presentation adds the clause "ν ∈ A and o(ν) > 0 ⇒ A ∩ ν ∈ ⋂ U⃗(ν)", the check of (R2) below survives (referee A).
- **Stem data.** sd(p) = ⟨t_1, …, t_n⟩ ∈ V_α, and A is the *top set*.
- Magidor forcing preserves all cardinals, and P_α makes α a singular strong limit of cofinality ω1 [Ma78] (CITED).
  The source also asks for all stem points above ω2; referee A notes that this only means forcing below a condition.

Let W = U(κ, ω1) and j: V → M = Ult(V, W).

**P_κ ∈ M, with the same conditions and order.** Coherence gives j(U⃗)↾κ = U⃗↾κ and j(U⃗)(κ) = ⟨U(κ, ζ) : ζ < ω1⟩,
so o^{j(U⃗)}(κ) = ω1. P(κ) ⊆ M, and the conditions and the order are Δ0 in V_κ, P(κ), U⃗↾κ and the ω1 top measures,
all of which lie in M. So P_κ^M = P_κ literally; this is where the truncation o(κ) := ω1 is needed. Also
j(⟨P_α⟩_α)(κ) = P_κ.

**The map π.** dom π is the set of conditions r of j(P_κ) = P^M_{j(κ)} whose points are all < κ and whose top set B
satisfies B ∩ κ ∈ ⋂_{ζ<ω1} U(κ, ζ) and min(B ∩ κ) > max stem point of r. Put π(r) = sd(r) ⌢ ⟨κ, B ∩ κ⟩ ∈ P_κ. Then
π ∈ M. The clause on B ∩ κ is needed: B = j(X) ∖ κ lies in every measure j(U⃗)(j(κ), ζ), yet B ∩ κ = ∅.

**(R1).** For q ∈ P_κ with top set A, j(q) = sd(q) ⌢ ⟨j(κ), j(A)⟩, because j↾V_κ is the identity; and j(A) ∩ κ = A.
So j(q) ∈ dom π and π(j(q)) = q.

**(R2).** Let r ∈ dom π with top set B, q ∈ P_κ with top set A_q, and t ∈ P_κ with t ≤ π(r) and t ≤ q; let A_t be
the top set of t. Put t⁺ = sd(t) ⌢ ⟨j(κ), B′⟩ with B′ = (B ∩ j(A_t) ∩ j(A_q)) ∖ (max stem(t) + 1).
- **t⁺ ∈ j(P_κ).** sd(t) ∈ V_κ uses the same measures. B′ lies in j(U⃗)(j(κ), ζ) for every ζ < ω1: it is the
  intersection of three such sets minus a bounded set, and these measures are uniform. And min B′ > max stem(t).
- **t⁺ ≤ r.**
  - The points of r are points of t, and their sets shrink, as in t ≤ π(r).
  - New points of t below the last point of r satisfy clauses that are identical in P_κ and in j(P_κ); they involve
    only sets below κ, which are the same in r and in π(r).
  - New points β of t above the last point of r satisfy β ∈ B ∩ κ ⊆ B, their t-sets are ⊆ (B ∩ κ) ∩ β = B ∩ β, and
    o(β) < ω1 = j(ω1) = o^{j(U⃗)}(j(κ)).
  - B′ ⊆ B.
- **t⁺ ≤ j(q).** The same checks, using j(A_q) ∩ κ = A_q.

So r and j(q) are compatible. (The factor j(A_t) in B′ is unnecessary but harmless. With B_1 ∩ … ∩ B_n in place of
B the same t⁺ gives (R2_fin), referee A.)

**Łoś.** W concentrates on {α : o(α) = ω1}, [α ↦ P_α]_W = P_κ and [α ↦ H]_W = j(H). So
M ⊨ "⊩_{P_κ} j(H) is C1" iff {α < κ : ⊩_{P_α} "H is C1"} ∈ W.

**Theorem 4.2 (reflection for Magidor forcing). PROVED.** In this setting, let H ∈ V be a graph such that
- **(ii_M)** {α < κ : ⊩_{P_α} "H is C1"} ∈ W.

Then ⊩_{P_κ} "H is C1". If in addition V(H) = κ⁺ and χ^V(H) > κ, then in V^{P_κ}: κ is a singular strong limit of
cofinality ω1 (CITED), κ⁺ is preserved, and χ(H) = κ⁺.

*Proof.*
- **C1.** Lemma 4.1 applies: (R0) holds because P_κ ∈ M with the same order and Magidor forcing preserves ω1; (R1)
  and (R2) were checked above; and Łoś turns (ii_M) into M ⊨ "⊩_{P_κ} j(H) is C1".
- **P_κ is κ-centred.** Finitely many conditions with the same stem data sd have the common extension
  sd ⌢ ⟨κ, ⋂_i A_i⟩. There are |V_κ| = κ stem data. So P_κ is κ⁺-c.c., and κ⁺ is preserved.
- **χ(H) = κ⁺.** Suppose p_0 ⊩ "ċ: V(H) → κ is proper". For each u pick p_u ≤ p_0 deciding ċ(u) = ξ_u, and colour u
  by (sd(p_u), ξ_u). This uses κ colours. An edge uv with equal colours would give compatible p_u, p_v, and a common
  extension would force ċ(u) = ċ(v), a contradiction. So χ^V(H) ≤ κ, contrary to the hypothesis. Hence
  χ^{V[G]}(H) > κ, and χ ≤ |V(H)| = κ⁺. ∎

### 4.3 Prikry forcing

**Proposition 4.3. PROVED.** Let o(κ) ≥ 2, W = U(κ, 1), and for α with o(α) ≥ 1 let P_α be Prikry forcing with the
measure U(α, 0). If ⊩_{P_α} "H is C1" for W-almost all α, then ⊩_{P_κ} "H is C1".

*Proof.* U(κ, 0) ∈ Ult(V, U(κ, 1)) by coherence, and Prikry forcing at κ is the same in M and in V, since P(κ) ⊆ M.
On dom π = {(s, B) ∈ j(P_κ) : s ⊆ κ, B ∩ κ ∈ U(κ, 0)} put π(s, B) = (s, B ∩ κ). (R1) holds as in 4.2. For (R2), let
t = (s_t, A_t) extend π(r) and q = (s_q, A_q), where r = (s_r, B). Then
t⁺ = (s_t, (B ∩ j(A_q)) ∖ (max s_t + 1)) extends r and j(q). Apply Lemma 4.1 and Łoś. ∎

This is weaker than [D, Lemma 6.6] (Lemma P′), which needs only C1 in V. It is recorded only to show that Lemma 4.1 is
not special to cofinality ω1.

### 4.4 Lévy collapse

**Proposition 4.4. PROVED.** Let U be a normal measure on κ and j: V → M = Ult(V, U). If
⊩_{Col(ω2, <α)} "H is C1" for U-almost all α, then ⊩_{Col(ω2, <κ)} "H is C1".

*Proof.* M^κ ⊆ M gives Col(ω2, <κ)^M = Col(ω2, <κ). It is ω2-closed, so it preserves ω1. For q ∈ P = Col(ω2, <κ),
|q| ≤ ℵ1 and q ⊆ V_κ, so j(q) = q. Put π(r) = r↾(κ × ω2), defined on all of j(P). (R1) is clear. For (R2): r agrees
with π(r) on κ × ω2, where q lives, so r ∪ q is a condition whenever π(r) ∪ q is. Łoś gives
[α ↦ Col(ω2, <α)]_U = Col(ω2, <κ). Apply Lemma 4.1. ∎

### 4.5 Interleaved collapses and Radin forcing (SKETCH, not claimed)

- **Magidor forcing with interleaved collapses.** Use the base Col(ω2, <κ_0), collapses Col(κ_ξ^{++}, <κ_{ξ+1})
  between consecutive points, and guiding generics K_ζ for the collapses in Ult(V, U(κ, ζ)), ζ < ω1. Choose them for
  all α by a function α ↦ K⃗_α, and define P_κ from K⃗_κ := j(α ↦ K⃗_α)(κ), so that P_κ = j(⟨P_α⟩_α)(κ) by
  construction. What must be checked:
  - (a) K⃗_κ is a legitimate guiding sequence in V. Referee A finds this plausible: dense subsets of
    Col(κ^{++}, <i_ζ(κ)) in Ult(V, U(κ, ζ)) are represented by κ-sequences of subsets of V_κ, which lie in M.
  - (b) (R2), as in 4.2, plus the amalgamation of the collapse functions of r and j(q) inside M via j(K⃗) (the step
    (P2) of [D, §7.6], run in M).
  - (c) κ-centredness, by stem data that include the collapse parts.
  - **The gap (referee A).** Magidor forcing with collapses needs the guiding generics to be *coherent*, not only
    generic: j_{U(κ,ζ)}(α ↦ K⃗_α)(κ) = K⃗_κ↾ζ for all ζ < ω1, and the analogue at each α. Defining
    K⃗_κ := j(α ↦ K⃗_α)(κ) does not give this by itself. It must be built into the choice of α ↦ K⃗_α, for example
    by induction on o(α). Coherent systems of this kind are standard under GCH (for example [Cu92]).
  - Once this is done, κ becomes ℵ_{ω1} (= ℶ_{ω1} under GCH) and κ⁺ becomes ℵ_{ω1+1}.
- **Radin forcing.** Let u be a measure sequence on κ of length ℓ whose generic club has cofinality ω1 (for example
  ℓ = ω1). Take a measure sequence u′ of length ℓ + 1 extending u, and W = u′(ℓ). Then u ∈ Ult(V, W), and the same
  (R1)/(R2) check should apply to stems below κ, with dom π requiring B ∩ V_κ ∈ ⋂u. Plausible (referee A); not
  written out.

### 4.6 What the hypothesis of Theorem 4.2 costs

**Proposition 4.6. PROVED.** In the setting of 4.2, assume 2^α = α⁺ for W-almost all α. (This is automatic under GCH.
It does not follow from 2^κ = κ⁺ in general.) Let H ∈ V have V(H) = κ⁺, χ(H) = κ⁺ and (ii_M). Then for W-almost all
α, V^{P_α} satisfies: α is a singular strong limit of cofinality ω1, and some spanning subgraph H_α of H has
χ(H_α) = α⁺ and is C1. So H_α is a killer of α⁺ in V^{P_α}, with no subgraph of chromatic number ℵ1 at all, and α⁺
is not a witness for ℵ1 there.

*Proof.*
1. **The pieces.** Fix in V an injection c: V(H) → 2^κ, reading each value as a function κ → 2. For an edge uv let
   δ(uv) < κ be the first coordinate where c(u) and c(v) differ, and for α < κ let H_α keep the edges with
   δ(uv) < α. Then v ↦ c(v)↾α properly colours H_α, so χ(H_α) ≤ 2^α = α⁺ for W-almost all α.
2. **χ(H_α) > α for W-almost all α.** This is an ultrafilter-limit argument, as in [D, Prop 6.4]. Otherwise pick, for
   W-almost all α, a proper colouring c_α: V(H) → α of H_α, and colour v by [α ↦ c_α(v)]_W. Since c_α(v) < α and W
   is normal, this class is an ordinal below [id]_W = κ, so κ colours are used. For an edge uv, δ(uv) < α for
   W-almost all α, since W is uniform. So c_α(u) ≠ c_α(v) for W-almost all α, and the classes differ. This colours H
   with κ colours, contradicting χ(H) = κ⁺.
3. **In V^{P_α}.** Since o(α) = ω1 > 0, α is measurable and |V_α| = α, so P_α is α-centred (stem data lie in V_α).
   - χ(H_α) > α survives, by the pigeonhole of Theorem 4.2.
   - χ(H_α) ≤ α⁺ survives, by the colouring of step 1; α⁺ is preserved, by the α⁺-c.c.
   - H_α ⊆ H, and H is C1 in V^{P_α} by (ii_M), so H_α is C1.
   - α is a singular strong limit of cofinality ω1 there (CITED).
   - A C1 graph with χ = α⁺ ≠ ℵ1 is a killer of α⁺ [D, Fact 3.1(c)]. ∎

### 4.7 Where the cofinality-ω1 case now lives

**Corollary 4.7. PROVED (from 4.2 and 4.6).** Assume the setting of 4.2, and let H ∈ V be a graph. Consider:
- **(C_κ)** ⊩_{P_κ} "H is C1";
- **(BASE)** ⊩_{P_α} "H is C1" for W-almost all α. (These α have o(α) = ω1.)

Then:
- (a) (BASE) ⇒ (C_κ), by Theorem 4.2.
- (b) If moreover V(H) = κ⁺, χ(H) = κ⁺ and 2^α = α⁺ for W-almost all α, then (BASE) implies that for W-almost all α,
  V^{P_α} contains a killer of α⁺, namely a spanning C1 subgraph H_α ⊆ H with χ(H_α) = α⁺, where α is a singular
  strong limit of cofinality ω1 (Proposition 4.6).
- (c) The converse (C_κ) ⇒ (BASE) is only a SKETCH (§4.8).

**Reading.**
- (BASE) concerns **small** Magidor forcings acting on a graph at the larger measurable κ. Unlike hypothesis (ii) of
  [D, Thm 7.6], where the small forcings are ω2-closed collapses and nothing is singularised, (BASE) already contains,
  by (b), killers at α⁺ one level down, for the pieces H_α of the same graph.
- At ordinals α with o(α) = ω1 exactly, the coherent sequence has no measure U(α, ω1), so Theorem 4.2 does not apply
  to P_α. (Lemma 4.1 itself could still apply through another embedding, if α has more strength in V than U⃗ records.)
- So the cofinality-ω1 case reduces to an indestructibility question of the same shape as [D, (Q5)]: a host at a
  measurable κ with o(κ) ≥ ω1 + 1 that stays C1 after the small Magidor forcings P_α. These small forcings
  singularise α to cofinality ω1, so (BASE) is not implied by indestructibility under ω2-closed forcings.

### 4.8 The converse (SKETCH, by referee A; not claimed)

Referee A sketches (C_κ) ⇒ (BASE) by the standard factorisation. It has not been written out in full.
1. From ⊩_{P_κ} "H is C1", elementarity gives M ⊨ "⊩_{j(P_κ)} j(H) is C1".
2. Below r_κ = ⟨⟨κ, κ ∖ ω3⟩, ⟨j(κ), j(κ) ∖ (κ + 1)⟩⟩, [BG, Def 2.2] gives j(P_κ)/r_κ ≅ P_κ × Q. The lower factor is
   Magidor forcing at κ computed from j(U⃗)(κ), which is P_κ. Q is the Magidor-type forcing with points in
   (κ, j(κ)).
3. In M[G_κ], the measures used by Q live on measurables above (2^κ)^M ≥ |P_κ|. By Lévy–Solovay, Q is dense in the
   Magidor forcing Q̄ built from the extended coherent sequence. Q̄ has the Prikry property and a σ-closed direct
   extension order, and two direct extensions of one condition are compatible.
4. Hence Q̄ adds no countable colouring to a graph Y ∈ M[G_κ] with χ(Y) = ℵ1: colour v by the value that a direct
   extension of the starting condition decides for ċ(v).
5. Q̄ preserves ω1. So a failure of C1 for j(H) in M[G_κ] would survive to M^{P_κ × Q}, contradicting step 1. Hence
   M ⊨ "⊩_{P_κ} j(H) is C1", and Łoś gives (BASE).

If this is completed, Theorem 4.2 becomes (BASE) ⟺ (C_κ), and Proposition 4.6 follows from (C_κ) as well.

## 5. The column spectrum

If Spec(G) has a gap (σ, θ] and 2^{<θ} ≤ θ, then every subgraph with χ ≤ 2^θ maps homomorphically into EH(θ, σ). So
gaps propagate upward exactly when χ(EH(θ, σ)) is small. This gives a necessary condition on every host in a GCH model
(Theorem 5.5), and a
positive tool in the Eskew–Hayut model (Corollaries 5.6–5.7).

**Lemma 5.1 (regular step; ZFC). PROVED; routine.** Let θ be an uncountable cardinal with 2^{|α|} ≤ θ for all α < θ,
and let σ be an infinite cardinal. Suppose every subgraph of G with χ ≤ θ has χ ≤ σ. Then every subgraph Y of G with
χ(Y) ≤ 2^θ has χ(Y) ≤ χ(EH(θ, σ)).

*Proof.* Fix a proper colouring c of Y with values in {0,1}^θ. For α < θ let Y_α keep the edges uv of Y with
c(u)↾α ≠ c(v)↾α. Then v ↦ c(v)↾α properly colours Y_α with at most 2^{|α|} ≤ θ colours, so χ(Y_α) ≤ σ. Fix proper
c_α: V(Y) → σ for Y_α and put Φ(v) = ⟨c_α(v)⟩_{α<θ}. Let uv ∈ E(Y), and let β be the first coordinate where c(u) and
c(v) differ. For every α > β, uv ∈ Y_α, so Φ(u)(α) ≠ Φ(v)(α). So Φ(u) and Φ(v) agree on at most |β + 1| < θ points,
and Φ is a homomorphism Y → EH(θ, σ). ∎

- The source states the lemma for regular θ. Referee B: regularity is never used; the only real hypothesis is
  2^{<θ} ≤ θ.
- **Credit (referee B).** This is the coordinate-graph scheme of [D, Prop 6.4] (Lopez's Proposition 2), with
  EH(θ, σ) in place of the ultrafilter limit. Eskew–Hayut use the size version (Erdős–Hajnal universality: if
  |V(G)| = κ and every subgraph on fewer than κ vertices has χ ≤ λ, then G maps into EH(κ, λ)). Lemma 5.1 replaces
  "small subgraphs" by "subgraphs of small chromatic number". That makes it size-free, and the size-free form is what
  Corollary 5.6 uses. Routine for an expert.

**Lemma 5.2 (limit step; ZFC). PROVED; routine.** Let θ be an infinite cardinal, and suppose every subgraph of G with
χ < θ has χ ≤ σ. Then every subgraph Y of G with χ(Y) ≤ θ has χ(Y) ≤ χ(EH(θ, σ)).

*Proof.* Take a proper g: V(Y) → θ, and let Y_α keep the edges uv with min(g(u), g(v)) < α. Then v ↦ min(g(v), α)
properly colours Y_α with |α| + 1 < θ colours, so χ(Y_α) ≤ σ. Fix proper c_α: V(Y) → σ for Y_α, and put
Φ(v) = ⟨c_α(v)⟩_{α<θ}. For an edge uv with β = min(g(u), g(v)), uv ∈ Y_α for every α > β, so Φ(u) and Φ(v) agree on at
most |β + 1| < θ points. ∎

- The source states it for regular limit θ. Referee B [PROVED]: it holds for **every** infinite cardinal θ, since
  nothing uses that θ is a limit.

**Lemma 5.3 (singular step; ZFC). PROVED; known: Komjáth [Ko02, Thm 4]; also Lopez [Lop26, Lemma 3(a)].** Let λ be
singular, σ < λ infinite, and suppose every subgraph of G with χ < λ has χ ≤ σ. Then every subgraph Y of G with
χ(Y) ≤ λ has χ(Y) ≤ σ.

*Proof.* Take a proper g: V(Y) → λ, cardinals λ_i (i < cf λ) cofinal in λ, and let i(v) be the least i with
g(v) < λ_i. The edges with i(u) = i(v) form a disjoint union of graphs, each properly coloured by g with fewer than λ
colours. So each has a proper colouring into σ, and so does their union; call it f. The edges with i(u) ≠ i(v) are
properly coloured by i with cf λ < λ colours, so they have a proper colouring f′ into σ. Then (f, f′) is a proper
colouring of Y with σ colours. ∎

- This is equivalent to Komjáth's Thm 4: every singular member of Spec(X) is a limit point of Spec(X). The source
  credited only our own working notes; the credit belongs to Komjáth.

**Lemma 5.4 (successor of a singular; ZFC). PROVED; known in substance.** Let λ be singular with σ^{cf λ} ≤ λ, and
suppose every subgraph of G with χ < λ has χ ≤ σ. Then every subgraph Y of G with χ(Y) ≤ λ⁺ has χ(Y) ≤ σ.

*Proof.* By König, σ^{cf λ} ≤ λ forces σ < λ. If χ(Y) ≤ λ, apply Lemma 5.3. Suppose χ(Y) = λ⁺, and run the proof of
[D, Thm 5.3] with σ-colourings:
- fix cardinals λ_j (j < cf λ) cofinal in λ, a proper colouring c: V(Y) → λ⁺, and an injection e: λ⁺ → ∏_j λ_j⁺,
  which exists by König;
- let Y_j keep the edges uv of Y with e(c(u))(j) ≠ e(c(v))(j). Then χ(Y_j) ≤ λ_j⁺ < λ, so by hypothesis Y_j has a
  proper colouring f_j: V(Y) → σ;
- every edge of Y lies in some Y_j, so v ↦ ⟨f_j(v)⟩_{j<cf λ} properly colours Y with σ^{cf λ} ≤ λ colours.

So χ(Y) ≤ λ, a contradiction. ∎

- **Credit (referee B).** It is the σ-form of [D, Thm 5.3], and in substance Yu/Lopez ([D, Thm 5.2(a)]) with the
  arithmetic weakened to the single σ at hand. Routine.

**Theorem 5.5 (the bottom of a C1 graph; GCH). PROVED; new in this form as far as found, an easy corollary of
5.1–5.4.** Let G have a subgraph with uncountable chromatic number, and let ρ be the least uncountable member of
Spec(G). Then one of the following holds:
- ρ = ℵ1, so G is not C1;
- ρ = θ⁺ with θ regular uncountable and χ(EH(θ, ω)) = θ⁺, its largest possible value;
- ρ is inaccessible and χ(EH(ρ, ω)) ≥ ρ.

*Proof.* Every subgraph of G with χ < ρ is countably chromatic.
- If ρ is singular, Lemma 5.3 with σ = ℵ0 makes every subgraph with χ ≤ ρ countably chromatic, a contradiction.
- If ρ = λ⁺ with λ singular, Lemma 5.4 with σ = ℵ0 applies, since 2^{cf λ} ≤ λ under GCH: a contradiction.
- If ρ = θ⁺ with θ regular uncountable: 2^{<θ} = θ under GCH, so Lemma 5.1 with σ = ℵ0 gives
  θ⁺ ≤ χ(EH(θ, ω)) ≤ |ω^θ| = 2^θ = θ⁺.
- If ρ is a regular limit cardinal, it is inaccessible under GCH, and Lemma 5.2 gives ρ ≤ χ(EH(ρ, ω)).
- Otherwise ρ = ℵ1. The cases are exhaustive. ∎

- **Consistency checks (referee B).** In GCH models of Komjáth 1988 type [Ko88] with a gap graph on ℵ2, Theorem 5.5 forces
  χ(EH(ω1, ω)) = ℵ2. In the Eskew–Hayut model χ(EH(ω1, ω)) = ℵ1, so C1 graphs cannot start at ℵ2 there. Both agree
  with the literature.
- **Strength.** A necessary condition on every host in a GCH model. It gives no information in L-like models, where
  the EH chromatic numbers are presumably full.

**Corollary 5.6 (in the Eskew–Hayut model). PROVED.** Assume **(EH\*)**: GCH below ℵ_ω, and χ(EH(ω_m, ω_n)) ≤ ω_{n+1}
for all n < m < ω. (EH\*) holds in the Eskew–Hayut model (§2); referee B checked it at the source. Then:
- (a) no C1 graph has chromatic number in [ℵ1, ℵ_{ω+1}];
- (b) if ℵ_{n+1} ≤ χ(G) ≤ ℵ_{ω+1}, then G has a subgraph of chromatic number exactly ℵ_{n+1};
- (c) every killer of a μ ≤ ℵ_{ω+1} is flat;
- (d) if no flat graph has χ = ℵ2, then every μ in [ℵ2, ℵ_{ω+1}] is a witness for ℵ1.

*Proof.*
- **(b)** Suppose ℵ_{n+1} ∉ Spec(G). We show by induction on m ≥ n + 1 that every subgraph of G with χ ≤ ℵ_m has
  χ ≤ ℵ_n.
  - m = n + 1: this is the assumption.
  - m → m + 1: Lemma 5.1 with θ = ℵ_m (2^{ℵ_{m−1}} = ℵ_m) and σ = ℵ_n bounds the chromatic number of every subgraph
    with χ ≤ 2^{ℵ_m} = ℵ_{m+1} by χ(EH(ω_m, ω_n)) ≤ ℵ_{n+1} ≤ ℵ_m. Then the case m applies.
  - Lemma 5.3 at ℵ_ω (σ = ℵ_n < ℵ_ω), and Lemma 5.4 at ℵ_{ω+1} (ℵ_n^{ℵ0} ≤ ℵ_{n+1} ≤ ℵ_ω under GCH below ℵ_ω), give
    χ(G) ≤ ℵ_n, a contradiction.
  - Only the case n < m of (EH\*) is used, and only GCH below ℵ_ω.
- **(a)** is (b) with n = 0.
- **(c)** A triangle-free subgraph T of a killer is C1, and χ(T) ≤ μ ≤ ℵ_{ω+1}. By (a), χ(T) ≤ ℵ0.
- **(d)** Let χ(G) = μ. By (b) with n = 1, G has a subgraph G′ with χ(G′) = ℵ2. G′ is not flat, so it has a
  triangle-free T with χ(T) ∈ {ℵ1, ℵ2}. By (b) with n = 0, T has a subgraph with χ = ℵ1, which is triangle-free. ∎

**Corollary 5.7 (referee B). PROVED.** Assume (EH\*).
- (i) For μ ∈ [ℵ2, ℵ_{ω+1}], μ is a witness for ℵ1 iff no flat graph has χ = μ.
- (ii) All μ in [ℵ2, ℵ_{ω+1}] are witnesses for ℵ1 iff no flat graph has χ = ℵ2.

*Proof.* (i) ⇒: a flat graph with χ = μ has no triangle-free subgraph with χ = ℵ1, so it is a killer of μ
([D, §7.3]; referee B cites Lemma R of mqun6j). ⇐: if χ(G) = μ and G is not flat, G has a triangle-free T with ℵ1 ≤ χ(T) ≤ ℵ_{ω+1}, and (b) with n = 0
gives a subgraph of T with χ = ℵ1. (ii) ⇐ is 5.6(d), and ⇒ is (i) at μ = ℵ2. ∎

- So in that model "ℵ_{ω+1} is a witness" **follows from** "(G1) at ℵ2". We do not know the converse for ℵ_{ω+1}
  alone; the source's "reduces to" should be read as "follows from" (referee B).
- **Credit (referee B).** Eskew–Hayut's Foreman–Laver-type corollary (§2) already gives, in the same model, the
  size-restricted induced version of (b) for graphs of size < ℵ_ω, from the same EH computation and the same
  homomorphism idea; it is the direct ancestor of 5.6(b). Foreman–Laver [FL88] has the first instance,
  [ℵ2, ℵ2] ↠ [ℵ1, ℵ1] (induced), under GCH, from a huge cardinal. New, as far as referee B knows: no restriction on
  the size of G (the price is that the subgraphs are not induced; non-induced is the form #1175 needs); the extension
  through ℵ_ω and ℵ_{ω+1}; and (c), (d) and 5.7.
- **Strength.** A clean, modest result. In that model it turns the #1175 question on [ℵ2, ℵ_{ω+1}] into (G1) at ℵ2.
  It does not decide (G1).

**Corollary 5.8 (ultrafilter widths). PROVED; the bound is standard.** Let θ carry a uniform σ⁺-complete ultrafilter
U, with σ infinite. Then χ(EH(θ, σ)) ≤ σ. Consequently:
- (a) if 2^{<θ} = θ, a gap (σ, θ] in Spec(G) extends to (σ, 2^θ];
- (b) with no arithmetic: if Spec(G) ∩ (σ, 2^{<θ}] = ∅, then Spec(G) ∩ (σ, 2^θ] = ∅;
- (c) with no arithmetic: a gap (σ, θ) in Spec(G) extends to (σ, θ].

*Proof.* Colour f: θ → σ by the unique x < σ with f⁻¹(x) ∈ U, which exists by σ⁺-completeness. Two functions with
the same colour agree on a set in U, which has size θ because U is uniform, so they are not adjacent. (a) is Lemma 5.1.
(b) is the proof of Lemma 5.1 verbatim: each Y_α there has χ ≤ 2^{|α|} ≤ 2^{<θ}, so the gap gives χ(Y_α) ≤ σ.
(c) is Lemma 5.2. ∎

- **The fix (referee B).** The source stated (a) without the hypothesis 2^{<θ} = θ. For θ = κ⁺, the example given,
  that hypothesis is 2^κ = κ⁺, which κ⁺-strong compactness does not provide. Forms (a) with the hypothesis, and (b),
  are correct.
- **Example.** θ = κ⁺ carries a uniform κ-complete ultrafilter when κ is κ⁺-strongly compact (Ketonen [Ke72]). Such a
  θ is never the θ of Theorem 5.5, where χ(EH(θ, ω)) = θ⁺.
- **Known.** The bound is standard: [D, Lemma 8.5(e)] and Eskew–Hayut's ultrafilter colouring.

**Lemma 5.9 (small κ-c.c. forcings; ZFC). PROVED; routine.** Let κ = κ^{<κ}, let H be C_κ, and let P be κ-c.c. with
|P| ≤ κ. Then in V^P, H is C_κ, and χ(H) > κ if this held in V.

*Proof.* κ^{<κ} = κ makes κ regular (by König), so P preserves κ and κ⁺. Let ġ name a map V(H) → κ. Each ġ(v) has a
nice name τ_v, given by a maximal antichain of size < κ labelled by elements of κ. There are at most
|P|^{<κ}·κ^{<κ} = κ nice names, so v ↦ τ_v is a map into κ in V, and it has a countable column f ∈ V. If uv is an
edge with f(u) = f(v), then τ_u = τ_v, so ġ(u) = ġ(v). So f is a countable column of ġ^G. The same map turns a name for
a proper κ-colouring of H into a proper κ-colouring in V. ∎

**Corollary 5.10. PROVED.** If moreover χ(H) = κ⁺ ≤ 2^κ, then κ is not measurable in V^P.

*Proof.* In V^P, χ(H) = κ⁺ ≤ 2^κ still holds, and H is C_κ. If κ were measurable there, [D, Prop 6.4] with σ = ℵ0
would give a map g into fewer than κ values with ℵ0 < χ(H_g) < κ, contradicting C_κ. ∎

- **Credit (referee B).** The technique is routine nice-name counting, as in Lévy–Solovay-type arguments. The
  application is new and useful, but small: Kunen's resurrection of measurability by forcing with a κ-Suslin tree
  [Ku78] is κ-c.c. of size κ, so it is blocked whenever the intermediate model has a C_κ graph with χ = κ⁺.
  Proposition 7.10 below is stronger.

## 6. In L

### Small graphs in L

**Input** ([Sh:347, Thm 4.1] with θ = ℵ1; checked at the source by referee B, §2). In L: if G is a graph on a regular
λ > ω with χ(G) ≥ ℵ1 and every initial segment G↾α (α < λ) countably chromatic, then G has a subgraph (not
necessarily induced) with χ exactly ℵ1.

**Proposition 6.1 (V = L). PROVED; known in substance (Shelah's theorem plus a routine induction).** Every graph X
with χ(X) ≥ ℵ1 and |X| < ℵ_{ω2} has a subgraph with χ exactly ℵ1.

*Proof,* by induction on λ = |X|.
- **λ ≤ ℵ1.** χ(X) ≤ |X| ≤ ℵ1, so χ(X) = ℵ1 and X itself works.
- **λ regular, λ > ℵ1.** Enumerate X in type λ. If some initial segment X↾α has χ ≥ ℵ1, it has size < λ, and the
  induction applies. Otherwise every initial segment is countably chromatic, and the input gives the subgraph.
- **λ singular.** Below ℵ_{ω2}, cf λ ∈ {ω, ω1}. Write X = ⋃_{i<cf λ} X_i, increasing, with |X_i| < λ. If some X_i
  has χ ≥ ℵ1, the induction applies. Otherwise colour v ∈ X_i ∖ ⋃_{j<i} X_j by (i, c_i(v)), where c_i is a proper
  ω-colouring of X_i. This is proper: an edge inside one difference set is separated by c_i, and an edge across two
  has distinct i. It uses cf λ · ℵ0 ≤ ℵ1 colours. So cf λ = ω is impossible, and if cf λ = ω1 then χ(X) = ℵ1 and X
  itself works. ∎

- **Credit.** Shelah [Sh:347, Thm 4.1] plus a routine induction (referee B). Komjáth [Ko02] reports Shelah's bound
  κ^{+κ} = ℵ_{ω1}, for induced subgraphs. The improvement to ℵ_{ω2} is the trivial case of cofinality κ = ω1, which
  works because the target is exactly κ. Proposition 6.1 gives non-induced subgraphs, which is all #1175 needs.
- ℵ_{ω2} is the right bound for this argument: the singular step fails first at cofinality ω2 (referee B).

**Corollary 6.2 (V = L). PROVED.** Let G have size < ℵ_{ω2} and no triangle-free subgraph of chromatic number exactly
ℵ1 (for example, a killer). Then G is flat.

*Proof.* A triangle-free subgraph T with χ(T) ≥ ℵ1 has, by Proposition 6.1, a subgraph with χ = ℵ1, and that subgraph
is triangle-free. ∎

**Consequences for #1175 at κ = ℵ1, in L.**
- For graphs of size < ℵ_{ω2}, "killer of μ" is the same as "flat graph with χ = μ". So in L, for such graphs, the
  question whether μ is a witness is exactly the Erdős–Hajnal flat-graph problem (G1) at μ. ([D, §7.3] gave one
  direction in ZFC.) Witness-hood itself quantifies over graphs of all sizes.
- With CH, [KS88, Thm 4] (a K_4-free graph with χ > 𝔠 has an uncountably chromatic triangle-free subgraph) shows: in
  L, every killer of a μ ≥ ℵ2 of size < ℵ_{ω2} contains K_4.
- In L, no C1 graph with χ ≥ ℵ1 has size < ℵ_{ω2}. C1 graphs with χ in [ℵ2, ℵ_{ω+1}] on at least ℵ_{ω2} vertices
  are **not** excluded in L; chromatic number does not reflect to small subgraphs in L ([Sh:347, Thm 3.1]; referee
  B).
- Killers of size ≥ ℵ_{ω2} are not covered.

### Theorem 6.3: χ(A(ω_n, ω)) = ℵ1 for every n ≥ 1 in L

Here a *tree order* on λ is a strict order <_T ⊆ ∈ such that every pred(v) = {u : u <_T v} is a chain, and
cone(b) = {v : b <_T v}. Since pred(v) ⊆ v, every chain is well ordered by <_T, which agrees with ∈ on it.

**Theorem 6.3. PROVED. New as far as we found** <!-- NOVELTY --> (we searched [Ko92], [EsHa24], [LHR17], [Ri13],
[Sh:347] and the web; see the credit paragraph below). Let n ≥ 1. Assume that for every k with 2 ≤ k ≤ n + 1 there is
a stationary S_k ⊆ E^{ω_k}_ω that does not reflect and carries ♦(S_k). Then χ(A(ω_k, ω)) ≥ ℵ1 for every
1 ≤ k ≤ n + 1.

- **The hypotheses.** ♦(S_k) guesses every X ⊆ ω_{k−1} as some A_δ ∩ ω_{k−1}, so it gives 2^{ℵ_{k−1}} = ℵ_k, and then
  |[ω_k]^{≤ℵ_{k−2}}| = ℵ_k^{ℵ_{k−2}} = ℵ_k. Conversely, 2^{ℵ_{k−1}} = ℵ_k gives ♦(S) for every stationary
  S ⊆ E^{ω_k}_ω. This is Shelah's theorem [Sh:922] (Diamonds, Proc. AMS 138 (2010) 2151–2161, arXiv:0711.3030), as
  stated in its abstract: if λ = χ⁺ = 2^χ and S ⊆ {δ < λ : cf δ ≠ cf χ} is stationary, then ♦_λ(S). Apply it with
  χ = ℵ_{k−1}; for k ≥ 2, cf χ = ℵ_{k−1} ≠ ℵ0. So the hypotheses amount to
  2^{ℵ_{k−1}} = ℵ_k plus a non-reflecting stationary subset of E^{ω_k}_ω, for 2 ≤ k ≤ n + 1.
- **In L.** □_{ω_{k−1}} gives a non-reflecting stationary subset of E^{ω_k}_ω [Je72], and ♦ holds on every stationary
  set. Under CH, χ(A(μ, ω)) ≤ 2^ℵ0 = ℵ1 [D, Lemma 8.5(a)]. So in L, **χ(A(ω_n, ω)) = ℵ1 for every 1 ≤ n < ω.**
- **Comparison with [D, Prop 8.8.2]** (the case n = 1, from □_{ω1} + 2^{ℵ1} = ℵ2). Both need 2^{ℵ1} = ℵ2. The gain is
  that □_{ω1} is replaced by the existence of one non-reflecting stationary S ⊆ E^{ω2}_ω, and no walks on ordinals
  are used. It is not a weakening of the arithmetic.
- Nothing from [D] is used except the block colouring of [D, Prop 8.8.2, Step 1].

The proof is an induction in three lemmas: Lemma 6.4 builds a graph on ω_{k+1} together with a tree that contains all
its edges; Lemma 6.5 builds injections that cohere exactly along the tree; Lemma 6.6 writes the rows.

**Inputs.**
- **(D+) ♦ with parameters.** Let λ be regular, S ⊆ λ stationary with ♦(S), and μ < λ. There are d_δ: δ → ω, π_δ < μ
  and b_δ < δ (δ ∈ S) such that for every c: λ → ω, q < μ and b < λ, the set
  {δ ∈ S : c↾δ = d_δ, π_δ = q, b_δ = b} is stationary.
  - *Proof.* Fix a pairing ⟨·,·⟩: λ × λ → λ and code (c, q, b) by A = {⟨0, q⟩, ⟨1, b⟩} ∪ {⟨2 + β, c(β)⟩ : β < λ}. On
    the club of δ > μ closed under the pairing and its inverse, with 2 + δ = δ, A ∩ δ determines q, b (when b < δ)
    and c↾δ. Decode the ♦(S)-guess A_δ in the same way, with arbitrary values when it has the wrong form. The set
    {δ : A ∩ δ = A_δ} is stationary; intersect it with that club and with (b, λ). ∎
- **(B) Block colouring.** Let λ be regular and S ⊆ E^λ_ω stationary and non-reflecting. Let H be a graph on λ whose
  edges are the pairs {β, δ} with δ ∈ S and β ∈ L_δ, where L_δ ⊆ δ and L_δ ∩ γ is finite for every γ < δ. Then H↾α
  is countably chromatic for every α < λ.
  - This is [D, Prop 8.8.2, Step 1, second bullet] verbatim, for any regular λ. By induction on α: successors are
    trivial. At a limit α take a closed cofinal C ⊆ α with 0 ∈ C and C ∩ S = ∅ (successor ordinals if cf α = ω; a
    club missing S, by non-reflection, if cf α > ω). A top δ in a block [γ, γ′) of C has δ > γ, since γ ∉ S, so
    L_δ ∩ γ is finite. Colour δ by its colour inside its block, together with the least m avoiding the finitely many
    m(β), β ∈ L_δ ∩ γ. ∎
- **Clique codes (ZFC).** There are f_ζ: ω1 → ω (ζ < ω1) with pairwise finite agreement, so K_{ℵ1} → A(ω1, ω).
  - Take injections e_α: α → ω (α < ω1), and put f_ζ(α) = e_α(ζ) for α > ζ. There is no agreement above
    max(ζ, ζ′).
  - Define f_ζ↾(ζ + 1) by diagonalising against the countably many f_ξ↾(ζ + 1), ξ < ζ: enumerate ζ + 1 = {α_i} and
    {ξ : ξ < ζ} = {ξ_j}, and let f_ζ(α_i) ∉ {f_{ξ_j}(α_i) : j ≤ i}. (For finite ζ, any choice that differs from every
    f_ξ at some point of ζ + 1 works, since agreement is then trivially finite.) ∎ (Compare [D, Lemma 8.5(f)].)

**Lemma 6.4 (tree lifting). PROVED.** Assume:
- λ is regular, θ < λ is an infinite cardinal, and |[λ]^{≤θ}| = λ;
- S ⊆ E^λ_ω is stationary, non-reflecting, and carries ♦(S);
- G′ is a graph on an ordinal μ ≤ θ⁺ < λ with χ(G′) ≥ ℵ1.

Then there are a tree order <_T on λ with |pred(v)| ≤ θ for all v, a graph H on λ and a map p: λ → μ such that:
1. p is a homomorphism H → G′;
2. H↾α is countably chromatic for every α < λ;
3. χ(H) ≥ ℵ1;
4. every edge {β, δ} of H with β < δ has β <_T δ.

*Construction.* Fix (D+) for λ, S and μ. Enumerate [λ]^{≤θ} as ⟨Y_i : i < λ⟩, and fix f: λ ∖ S → λ with every fibre
unbounded. By recursion on v < λ define pred(v), p(v) and, for v ∈ S, L_v. Then u <_T v iff u ∈ pred(v).
- **v ∉ S.** If Y_{f(v)} ⊆ v is a chain of T↾v, let pred(v) be its downward closure in T↾v; otherwise pred(v) = ∅.
  Put p(v) = 0 and L_v = ∅.
- **v = δ ∈ S.** Put p(δ) = q := π_δ. For β < δ and n < ω let Z(β) = {γ < δ : β <_T γ},
  A_n(β) = {γ ∈ Z(β) : d_δ(γ) = n, p(γ) ~_{G′} q} and U(β) = {n : A_n(β) is cofinal in δ}.
  - Fix γ_k ↗ δ, and a list n_0, n_1, … of ω in which each n occurs infinitely often. Put β_0 = b_δ. Given β_k: if
    Z(β_k) is not cofinal in δ, abort; if n_k ∈ U(β_k), let β_{k+1} ∈ A_{n_k}(β_k) with β_{k+1} > max(γ_k, β_k), and
    call it a **hit**; otherwise let β_{k+1} ∈ Z(β_k) with β_{k+1} > max(γ_k, β_k).
  - If the construction did not abort: pred(δ) = {β_k : k < ω} ∪ ⋃_k pred(β_k), and L_δ is the set of hits. If it
    aborted: pred(δ) = ∅ and L_δ = ∅.
- H has the edges {β, δ} with δ ∈ S and β ∈ L_δ.

*Checks.*
- **T is a tree order.** pred(v) ⊆ v is downward closed in T↾v: for v ∉ S by definition; for δ ∈ S because
  β_0 <_T β_1 <_T … is a chain, so the union of the pred(β_k) ∪ {β_k} is its downward closure. By induction, the
  downward closure of a chain of a tree is a chain, so <_T is transitive and every pred(v) is a chain.
- **Sizes.** |pred(v)| ≤ θ, since a countable union of sets of size ≤ θ has size ≤ θ.
- **Liveness.** Every cone(b) is unbounded: {b} = Y_i for some i, and every v ∉ S with f(v) = i and v > b has
  b ∈ pred(v).
- **Upper bounds.** Every chain Y of T of size ≤ θ has unboundedly many upper bounds: the v ∉ S with Y_{f(v)} = Y and
  v > sup Y.
- **(1) and (4).** A hit β of δ has p(β) ~ q = p(δ), and β ∈ pred(δ).
- **(2).** β_{k+1} > γ_k, so L_δ ∩ γ_j ⊆ {β_1, …, β_j} is finite for every j. Apply (B).

*Proof of (3).* Suppose c: λ → ω is proper on H. For b < λ and q < μ let
U_q(b) = {n : {γ ∈ cone(b) : c(γ) = n, p(γ) ~ q} is unbounded in λ}. If b <_T b′ then U_q(b′) ⊆ U_q(b). Call b
**q-stable** if U_q(b′) = U_q(b) for every b′ ∈ cone(b).
- **Claim 1 (density).** For every b and q there is a q-stable b* ∈ {b} ∪ cone(b). Otherwise build
  b = b_0 <_T b_1 <_T … of length ω1 with U_q(b_{i+1}) ⊊ U_q(b_i): use non-stability at successor steps, and at
  countable limits an upper bound of the chain (which exists, since ℵ0 ≤ θ); monotonicity keeps the sequence
  non-increasing. Picking n_i ∈ U_q(b_i) ∖ U_q(b_{i+1}) gives ℵ1 distinct natural numbers. Contradiction. ∎
- **The club E.** Let E be the set of δ > μ closed under the maps (β, γ) ↦ the least v > γ in cone(β);
  (β, q, n, γ) ↦ the least v > γ in cone(β) with c(v) = n and p(v) ~ q, when n ∈ U_q(β); and (β, q, n) ↦ a bound of
  {γ ∈ cone(β) : c(γ) = n, p(γ) ~ q}, when n ∉ U_q(β). It is a club, since λ is regular and μ < λ. For δ ∈ E ∩ S
  with d_δ = c↾δ and q = π_δ, at every β < δ the set Z(β) is cofinal in δ and U(β) = U_q(β). So the construction at
  δ does not abort.
- **Claim 2 (goodness).** Let b be q-stable and S_{q,b} = {δ ∈ S ∩ E : d_δ = c↾δ, π_δ = q, b_δ = b}, which is
  stationary by (D+). Every δ ∈ S_{q,b} lies in cone(b), has p(δ) = q, and satisfies c(δ) ∉ U_q(b). Indeed the chain
  of δ starts at β_0 = b, so every β_k ∈ {b} ∪ cone(b), and U(β_k) = U_q(β_k) = U_q(b). Every n ∈ U_q(b) is
  scheduled at some k, so it produces a hit β_{k+1} with c(β_{k+1}) = n. If c(δ) = n ∈ U_q(b), the edge
  {β_{k+1}, δ} would be monochromatic. ∎
- **Claim 3 (the chain and the colouring).** Enumerate μ = {q_ξ : ξ < μ}. Build nodes a_0 = 0 ≤_T a_1 ≤_T … (ξ < μ):
  a_{ξ+1} is a q_ξ-stable element of {a_ξ} ∪ cone(a_ξ) (Claim 1); at a limit ξ, a_ξ is an upper bound of
  {a_ζ : ζ < ξ}, a chain of size ≤ θ because ξ < μ ≤ θ⁺. Put b_ξ = a_{ξ+1}, and let g(q_ξ) be a colour that c takes
  on a stationary subset W_ξ of S_{q_ξ, b_ξ}. By Claim 2, g(q_ξ) ∉ U_{q_ξ}(b_ξ). Let q_ξ ~ q_ζ in G′ with ξ < ζ.
  Then b_ξ ≤_T b_ζ, so W_ζ is an unbounded subset of cone(b_ζ) ⊆ cone(b_ξ). Its points have colour g(q_ζ) and label
  q_ζ ~ q_ξ. Hence g(q_ζ) ∈ U_{q_ξ}(b_ξ), and g(q_ζ) ≠ g(q_ξ). So g is a proper ω-colouring of G′, contradicting
  χ(G′) ≥ ℵ1. ∎

**Lemma 6.5 (exact coherence along the tree). PROVED.** Let λ = κ⁺, and let <_T be a tree order on λ with
|pred(v)| ≤ θ for all v, where θ < cf κ. Then there are injections e_v: v → κ (v < λ) with e_u = e_v↾u whenever
u <_T v.

*Proof.* Partition κ into sets P_ι (ι < κ) of size κ, and put W_ι = ⋃_{ι′<ι} P_{ι′}. By recursion on v, build e_v
together with ι(v) < κ such that ran(e_v) ⊆ W_{ι(v)}.
- The e_u (u ∈ pred(v)) form a ⊆-chain, by induction. So e⁰ = ⋃_{u∈pred(v)} e_u is an injection with domain
  σ = sup pred(v) ≤ v.
- ι* = sup_{u∈pred(v)} ι(u) < κ, since there are at most θ < cf κ of them. P_{ι*} misses every W_{ι(u)} ⊇ ran(e_u).
- Let e_v extend e⁰ by an injection [σ, v) → P_{ι*}, which exists because |v| ≤ κ. Put ι(v) = ι* + 1.
- For u <_T v, e_u ⊆ e⁰ ⊆ e_v. ∎

**Lemma 6.6 (rows along the tree). PROVED.** Let λ = κ⁺, ν an infinite cardinal, and H a graph on λ such that H↾α
is countably chromatic for all α < λ, every edge {β, δ} with β < δ has β <_T δ for a tree order with injections e_v
as in Lemma 6.5, and Φ: H → A(κ, ν) is a homomorphism. Then H → A(λ, ν).

*Proof.* Let c_α: α → ω properly colour H↾α. Define the row z_v: λ → ω by z_v(α) = 2c_α(v) + 2 for α > v,
z_v(v) = 0, and z_v(α) = 2Φ(v)(e_v(α)) + 1 for α < v. Take an edge with β < δ. No coordinate α ≥ β agrees: for
α > δ, c_α separates β and δ; at α = δ, z_δ(δ) = 0 and z_β(δ) ≥ 2; for β < α < δ, z_β(α) is even and z_δ(α) is odd;
at α = β, z_β(β) = 0 and z_δ(β) is odd. For α < β, e_δ(α) = e_β(α) because β <_T δ, so z_β(α) = z_δ(α) iff
e_β(α) ∈ agree(Φβ, Φδ). Since e_β is injective, the agreement has size ≤ |agree(Φβ, Φδ)| < ν. And z_β ≠ z_δ. ∎

This is the row scheme of [D, Prop 8.8.2, Step 4], with the □-coherence of the injections replaced by exact coherence
along a tree that contains the edges. No incoherence set and no diagonalisation remain.

*Proof of Theorem 6.3.*
- **Base.** G_1 = K_{ℵ1}, and R_1: G_1 → A(ω1, ω) is given by the clique codes. χ(G_1) = ℵ1.
- **Step k → k + 1 (1 ≤ k ≤ n).** Apply Lemma 6.4 with λ = ω_{k+1}, θ = ℵ_{k−1}, S = S_{k+1} and G′ = G_k (so
  μ = ω_k = θ⁺; |[ω_{k+1}]^{≤ℵ_{k−1}}| = ℵ_{k+1} by the remark on the hypotheses). This gives T, G_{k+1} and
  p_k: G_{k+1} → G_k. Lemma 6.5 applies with κ = ω_k, since θ = ℵ_{k−1} < cf ω_k. Lemma 6.6 with Φ = R_k ∘ p_k gives
  R_{k+1}: G_{k+1} → A(ω_{k+1}, ω). And χ(G_{k+1}) ≥ ℵ1 by Lemma 6.4(3).
- Hence χ(A(ω_{k+1}, ω)) ≥ χ(G_{k+1}) ≥ ℵ1. ∎

The graphs form an inverse system G_1 ← G_2 ← G_3 ← … (via the p_k), with R_k: G_k → A(ω_k, ω).

**Credit and novelty.** New as far as we found. <!-- NOVELTY --> The ingredients are standard: ♦-ladder graphs on
non-reflecting stationary sets (Shelah [Sh:347]), tree bookkeeping, and the row scheme of [D, Prop 8.8.2]. The p1175N
session searched Komjáth [Ko92], Eskew–Hayut [EsHa24], Lambie-Hanson–Rinot [LHR17], Rinot's 2013 preprint [Ri13],
[Sh:347] (through referee B's notes) and the web (two searches), and did not find Theorem 6.3 or χ(A(ω_n, ω)) = ℵ1
(n ≥ 2) in L. Referee P2 knows no source for either, and its three arXiv searches returned nothing. A classical source
(Erdős–Hajnal 1968 [EH68], Todorcevic's survey [To11], Komjáth's surveys) is not excluded.

### Lifting without a tree

**Lemma 6.7 (♦ lifting). PROVED; checked by its author and by referee P2 only.** Let λ be a regular uncountable cardinal
and S ⊆ E^λ_ω a stationary set that does not reflect and carries ♦(S). Let G′ be a graph with |V(G′)| < λ and
χ(G′) ≥ ℵ1. Then there are a graph G on λ and a homomorphism p: G → G′ such that G↾α is countably chromatic for
every α < λ and χ(G) = ℵ1.

*Proof.*
- **(D) ♦ with a parameter.** Identify V(G′) with an ordinal μ < λ. As in (D+), there are d_γ: γ → ω and π_γ < μ
  (γ ∈ S) such that for every c: λ → ω and q < μ the set {γ ∈ S : c↾γ = d_γ, π_γ = q} is stationary.
- **Construction.** By recursion on γ < λ define p(γ) and L_γ ⊆ γ. For γ ∉ S: p(γ) = q_0 (a fixed vertex) and
  L_γ = ∅. For γ ∈ S: p(γ) = π_γ; for q ∈ V(G′) and n < ω put A^γ_{q,n} = {β < γ : d_γ(β) = n, p(β) ~_{G′} q} and
  U^γ_q = {n : A^γ_{q,n} is cofinal in γ}. If U^γ_{p(γ)} = ∅, let L_γ = ∅. Otherwise fix γ_0 < γ_1 < … cofinal in γ
  and a list n_0, n_1, … of U^γ_{p(γ)} in which every member occurs infinitely often; choose
  β_k ∈ A^γ_{p(γ), n_k} with β_k > max(γ_k, β_{k−1}), and let L_γ = {β_k : k < ω}. G has the edges {β, γ} with
  γ ∈ S and β ∈ L_γ.
- **p is a homomorphism**, since β ∈ L_γ lies in some A^γ_{p(γ),n}. **Initial segments** are countably chromatic by
  (B). Back-degrees are countable, so a greedy colouring gives **χ(G) ≤ ℵ1**.
- **χ(G) ≥ ℵ1.** Suppose c: λ → ω is proper. For q ∈ V(G′) and n < ω let A_{q,n} = {β : c(β) = n, p(β) ~ q} and
  U_q = {n : A_{q,n} unbounded in λ}. Fewer than λ pairs (q, n) have A_{q,n} bounded; let b* < λ bound them all. Let
  E = {γ > b* : A_{q,n} ∩ γ is cofinal in γ for every (q, n) with n ∈ U_q}, a club. For γ ∈ S ∩ E with d_γ = c↾γ,
  U^γ_q = U_q for every q. For each q the set T_q = {γ ∈ S ∩ E : d_γ = c↾γ, π_γ = q} is stationary, and c(γ) ∉ U_q
  for γ ∈ T_q: otherwise n = c(γ) ∈ U^γ_{p(γ)}, so L_γ meets A_{q,n} ∩ γ and some edge {β, γ} is monochromatic. Some
  value g(q) is taken by c on a stationary T′_q ⊆ T_q, and g(q) ∉ U_q. If q′ ~ q in G′, then
  A_{q, g(q′)} ⊇ T′_{q′} is unbounded, so g(q′) ∈ U_q and g(q′) ≠ g(q). So g is a proper ω-colouring of G′, a
  contradiction. ∎

Lemma 6.4 is the tree version of Lemma 6.7, and only Lemma 6.4 is used in Theorem 6.3.

**Corollary 6.8. PROVED.** In L, χ(A(ω_{n+1}, ω_n)) ≥ ℵ1 for every n ≥ 1.

*Proof.* E(A(μ, ω)) ⊆ E(A(μ, ν)) for ν ≥ ω [D, Lemma 8.5(b)], so χ(A(ω_{n+1}, ω_n)) ≥ χ(A(ω_{n+1}, ω)) ≥ ℵ1 by
Theorem 6.3. ∎

(The source derives this, and χ(A(η⁺, η)) ≥ ℵ1 in L for singular η, from Lemma 6.7 and a row lemma of unpublished
notes. We state only the instance that follows from Theorem 6.3, and do not claim the η⁺ instance.)

### What Theorem 6.3 does not give

- **Not (K).** A failure of (K) at ℵ_ω needs χ(A(ℵ_ω, ν)) to be unbounded below ℵ_ω ([D, (Q2)]). Even
  χ(A(ℵ_ω, ν)) ≥ ℵ1 for a single ν < ℵ_ω is open in L. By restriction [D, Lemma 8.5(b)], a graph that maps into
  A(ℵ_ω, ν) maps into every A(ω_n, ν) with ω_n ≥ ν; a lower bound at ℵ_ω needs one graph that serves all widths at
  once.
- **The regular-width form of (K′) fails in L with κ = ℵ0. PROVED.** Consider (K′_reg): there is κ < η such that,
  for cofinally many ν < η, some *regular* μ < η with μ > ν has χ(A(μ, ν)) ≤ κ. By Theorem 6.3 and monotonicity in
  ν, in L χ(A(ω_n, ν)) ≥ χ(A(ω_n, ω)) ≥ ℵ1 for every n ≥ 1 and every infinite ν ≤ ω_n. So κ = ℵ0 is impossible in L,
  and no proof of (K) in L can go through countable colourings of the regular widths. This says nothing about the
  (K′) of [D, Thm 8.6], which allows μ = η, and nothing about (K).
- **The inverse limit. PROVED.** Let lim← G_n be the graph of threads (x_n)_{n≥1} with p_n(x_{n+1}) = x_n, two
  threads being adjacent iff they are adjacent at every level. It maps into A(ℵ_ω, ω1): split ℵ_ω into blocks of size
  ω_n (n ≥ 1) and put R_n(x_n) on block n; the agreement of adjacent threads is a countable union of finite sets. So
  **χ(lim← G_n) ≥ ℵ1 would give χ(A(ℵ_ω, ω1)) ≥ ℵ1.**
- **No homomorphism G_n → lim← G_n exists (n ≥ 1). PROVED.** Composed with lim← G_n → A(ℵ_ω, ω1), it would send G_n,
  which has ω_n < ℵ_ω vertices, onto a subgraph of A(ℵ_ω, ω1) on fewer than ℵ_ω vertices. That image is countably
  chromatic [D, Lemma 8.5(c)], and pulling back its colouring gives χ(G_n) ≤ ℵ0, a contradiction.
- **Labels must be large. PROVED.** If H → G′ → A(ℵ_ω, ν) with |V(G′)| ≤ ℵ_ω, then χ(H) ≤ ℵ0: the image of G′ is
  countably chromatic by [D, Lemma 8.5(c)], and its colouring pulls back. So no lifting through a label graph on at
  most ℵ_ω vertices gives an uncountably chromatic graph that maps into A(ℵ_ω, ν).

## 7. Obstructions to constructing a host

Each item below proves that a natural way of building a host, or of moving C1 between models, cannot work as stated.

### 7.1 Online columns

**Definition.** Let H be a graph on an ordinal λ and S = ⋃_{u<λ} ^{u+1}ω1. An *online column strategy* for H is a map
Φ: S → ω such that for all u < v < λ with uv ∈ E(H) and every t: v + 1 → ω1 with t(u) ≠ t(v),
Φ(t↾(u+1)) ≠ Φ(t). H is *online C1* (OC1) if it has one: the colour of u may depend on f only through f↾(u+1).
- OC1 implies C1: for f: λ → ω1 put g(u) = Φ(f↾(u+1)); if uv ∈ H_f with u < v, apply the definition to
  t = f↾(v+1).
- OC1 goes up: if N ⊆ V is transitive, H and Φ lie in N, and N and V have the same ω1 and the same functions from
  ordinals below λ into ω1, then Φ is still an online column strategy in V, since the defining condition quantifies
  only over objects that N and V share. (Plain C1 is Π¹₂ over H(λ) and does not go up in this way.)

**Proposition 7.1 (OC1 is degenerate). PROVED; new as far as found (no reference found by referee C).**
- (a) If H is OC1, then χ(H) ≤ ℵ0. So OC1 is equivalent to χ(H) ≤ ℵ0, and the upward transfer above says nothing
  about hosts.
- (b) Countable lookahead is degenerate too. Let β: λ → λ with u < β(u) < u + ω1 for every u. Let Φ assign to each u
  and each s: β(u) → ω1 a colour Φ(u, s) ∈ ω, such that Φ(u, f↾β(u)) ≠ Φ(v, f↾β(v)) for every f: λ → ω1 and every
  edge uv with f(u) ≠ f(v). Then χ(H) ≤ ℵ0.

*Proof of (a).*
1. Let Φ be an online column strategy. Define f: λ → ω1 by recursion. Suppose f↾v is defined, and write
   col(u) = Φ(f↾(u+1)) for u < v and N⁻(v) = {u < v : uv ∈ E(H)}.
2. For ξ < ω1 put φ(ξ) = Φ(f↾v ∪ {(v, ξ)}) and B_ξ = {col(u) : u ∈ N⁻(v), f(u) = ξ} ⊆ ω.
3. The definition of Φ, applied to t = f↾v ∪ {(v, ξ)}, gives col(u) ≠ φ(ξ) for u ∈ N⁻(v) with f(u) ≠ ξ. So
   φ(ξ) ∉ B_ζ for every ζ ≠ ξ.
4. Some ξ has φ(ξ) ∉ B_ξ. Otherwise φ(ξ) ∈ B_ξ ∌ φ(ζ) for all ξ ≠ ζ, and φ would inject ω1 into ω.
5. Let f(v) be the least such ξ. Then col(v) = φ(f(v)). (If N⁻(v) = ∅, every ξ works.)
6. col is a proper colouring of H into ω. Let u ∈ N⁻(v). If f(u) ≠ f(v), then col(u) ≠ col(v) by step 3. If
   f(u) = f(v) = ξ, then col(u) ∈ B_ξ and col(v) = φ(ξ) ∉ B_ξ.
7. Conversely, a proper colouring d: λ → ω gives the strategy Φ(t) = d(max dom t). ∎

Referee C adds that the conclusion is χ(H) ≤ ℵ0 for H itself, not only for the column graphs, and that in the
setting of the upward transfer the recursion runs in N, so H is already countably chromatic in N.

*Proof of (b).*
- **The intervals (referee C).** λ splits into consecutive countable intervals I_i = [δ_i, δ_{i+1}) with
  β(u) ≤ δ_{i+1} for u ∈ I_i: start from δ_i + 1 and close under u ↦ β(u) in ω steps; each step stays below
  δ_i + ω1, because cf ω1 > ω; take unions at limits.
- Build f interval by interval. Write col(u) = Φ(u, f↾β(u)); for u ∈ I_i it is fixed once f↾δ_{i+1} is fixed.
  1. Suppose f↾δ_i is defined. Fix injections σ_v: ω1 → ω1 (v ∈ I_i) with pairwise disjoint ranges. For ξ < ω1 let
     f_ξ = f↾δ_i ∪ {(v, σ_v(ξ)) : v ∈ I_i}, and let col_ξ(v) be the resulting colour of v ∈ I_i.
  2. Edges inside I_i are safe: their ends get different labels (disjoint ranges), so their colours differ.
  3. For v ∈ I_i and ζ < ω1 put B^v_ζ = {col(u) : u ∈ N⁻(v) ∩ δ_i, f(u) = ζ}, and
     Bad_v = {ξ : col_ξ(v) ∈ B^v_{σ_v(ξ)}}. For ξ ≠ ξ′ in Bad_v, the property of Φ applied to f_{ξ′} gives
     col_{ξ′}(v) ∉ B^v_{σ_v(ξ)}, since those u have label σ_v(ξ) ≠ σ_v(ξ′). As col_ξ(v) ∈ B^v_{σ_v(ξ)}, the colours
     col_ξ(v) and col_{ξ′}(v) differ. So ξ ↦ col_ξ(v) is injective on Bad_v, and Bad_v is countable.
  4. I_i is countable, so some ξ lies outside ⋃_{v∈I_i} Bad_v. Put f↾I_i = f_ξ↾I_i.
  5. Back-edges u < δ_i ≤ v are safe: if f(u) ≠ f(v), the colours differ by the property of Φ; if f(u) = f(v), then
     ξ ∉ Bad_v gives col(u) ≠ col(v).
- So col is a proper ω-colouring of H. ∎

The proof breaks down for lookahead of length ℵ1, since a union of ℵ1 countable bad sets can cover ω1.

**Meaning.** An adversary who may choose f(v) after seeing the colourer's replies on ω1 candidate labels forces a
proper colouring of H itself. So no form of C1 in which the colour of u depends on f only through f↾(u+1), or through
a lookahead β(u) < u + ω1, can serve a host. So the colour of some u must depend on f at a point ≥ u + ω1; it cannot
be computed from f↾β(u) for any β(u) < u + ω1.

### 7.2 Trees of attempts

Fix an infinite cardinal η and λ = η⁺. Let 𝒞 be a set of graphs Γ = (α, E) on ordinals α < λ, closed under initial
segments Γ↾β. Write Γ ⊑ Γ′ for Γ = Γ′↾dom Γ, and Γ + N for Γ plus one new top vertex joined exactly to N ⊆ dom Γ.
𝒞_succ is the set of members on successor ordinals, and top(Γ) is the last vertex.

**Definition.** 𝔾(𝒞) is the graph on 𝒞_succ in which Γ ~ Γ′ iff Γ ⊏ Γ′ and top(Γ) is adjacent to top(Γ′) in Γ′.

This framework is from our idea round (Claude Fable 5.2). Referee B checked Lemma 7.2 to Proposition 7.5.

**Lemma 7.2. PROVED; elementary.** For Γ ∈ 𝒞, β ↦ Γ↾(β+1) is an isomorphism of Γ onto an induced subgraph of 𝔾(𝒞).
Adjacent vertices are ⊑-comparable, so every clique of 𝔾(𝒞) lies on a branch. 𝔾(𝒞) is triangle-free iff all
members of 𝒞 are (the three tops of a triangle on a ⊑-chain form a triangle in its largest member; the same
argument gives "K_n-free iff all members are"). |𝔾(𝒞)| ≤ 2^η. ∎

**Theorem 7.3 (lower bound; ZFC). PROVED; a standard stabilisation argument, not found in this abstract form
(referee B).** Assume:
- **(U)** 𝒞 is closed under unions of ⊑-chains of length < λ;
- **(J)** for every continuous ⊑-chain ⟨Γ_i : i ≤ δ⟩ in 𝒞 with δ ≤ η and Γ_{i+1} ∈ 𝒞_succ for i < δ, the graph
  Γ_δ + {top(Γ_{i+1}) : i < δ} is in 𝒞. (δ = 0 gives an isolated new top.)

Then χ(𝔾(𝒞)) > η. With 2^η = η⁺, χ(𝔾(𝒞)) = η⁺.

*Proof.* Let c: 𝒞_succ → η. For Γ ∈ 𝒞 put R(Γ) = {c(Γ′) : Γ ⊏ Γ′ ∈ 𝒞_succ}. It is nonempty by (J) with δ = 0, and
it decreases along ⊑. Call Γ *stable* if R(Γ′) = R(Γ) for all Γ′ ⊒ Γ. A stable Γ* exists: otherwise (U) gives a chain
of length λ along which R strictly decreases cofinally often, which needs η⁺ distinct elements of η. Enumerate
R(Γ*) = {ξ_i : i < δ}, δ ≤ η. Build a continuous chain Γ_0 = Γ*, Γ_{i+1} ⊐ Γ_i in 𝒞_succ with c(Γ_{i+1}) = ξ_i
(possible, since R(Γ_i) = R(Γ*)), with unions at limits. Let Γ′ = Γ_δ + {top(Γ_{i+1}) : i < δ} ∈ 𝒞_succ. Then
c(Γ′) ∈ R(Γ*), say c(Γ′) = ξ_i = c(Γ_{i+1}), and Γ_{i+1} ~ Γ′. So c is not proper. ∎

**Proposition 7.4 (the price of labels; ZFC). PROVED; elementary, new in this form (referee B).** Let 𝒞⁺ be the class
of pairs (Γ, x) with Γ ∈ 𝒞 and x: dom Γ → ω1, with the tree structure and the graph 𝔾(𝒞⁺) defined as for 𝒞, and put
g*(Γ, x) = x(top Γ). Assume 𝒞 is closed under unions of countable chains and under Γ + N for every countable N. Then
𝔾(𝒞⁺)_{g*} is not countably chromatic. So 𝔾(𝒞⁺) has a subgraph of chromatic number exactly ℵ1; it is not C1, and
not a host.

*Proof.* Let f: 𝒞⁺_succ → ω, and let R(P) be the set of f-values of proper extensions of P. A strictly decreasing
chain of subsets of ω is countable, so a stable P* exists. Enumerate R(P*) = {n_k : k < K}, K ≤ ω. Build
P_{k+1} ⊐ P_k with f(P_{k+1}) = n_k, and let t_k be its top and ξ_k its top label. Pick ξ ∈ ω1 ∖ {ξ_k : k < K}. Let
P′ extend the union by a top labelled ξ joined to all the t_k. Then f(P′) = n_k for some k, P_{k+1} ~ P′, and the
labels differ. So f is not a countable column of g*. ∎

Referee B notes that Proposition 7.4 uses only joins to the tops of countable chains, that is, (J) at countable δ.

**Proposition 7.5 (absoluteness). PROVED; trivial.** Let 𝒞 be definable over (H_{η⁺}, ∈) with parameters, and let P
be ≤η-distributive. Then H_{η⁺}, 𝒞, the chains of length < η⁺ and 𝔾(𝒞) are the same in V^P, (U) and (J) are
first-order over H_{η⁺}, and Theorem 7.3 holds in V^P. So no such forcing lowers χ(𝔾(𝒞)) to η. ∎

So a tree of attempts with the rules (U) and (J) gives a lower bound that is a ZFC game argument, the same for every
cofinality of η and absolute for ≤η-distributive forcing. The question is whether a join rule can support
Theorem 7.3 and still allow a countable column for every g: 𝒞_succ → ω1. (Our idea round calls this the Online Host
Problem. Referee B: its claimed equivalence with the existence of a host is informal, and we do not state it.)
Theorem 7.6 answers the question negatively for the standard join rule.

**Theorem 7.6 (tree-of-attempts joins are never C1, for the standard join rule; ZFC). PROVED; new (the framework is
the project's own).** Let η ≥ ℵ1 and assume:
- (U) as above;
- **(J_0)** Γ + ∅ ∈ 𝒞 for Γ ∈ 𝒞;
- **(J_η)** for every continuous ⊑-chain ⟨Γ_i : i ≤ η⟩ in 𝒞 with Γ_{i+1} ∈ 𝒞_succ,
  Γ_η + {top(Γ_{i+1}) : i < η} ∈ 𝒞.

(These already give the conclusion of Theorem 7.3: enumerate R(Γ*) in type η with repetitions. (J) contains (J_0) and
(J_η), so the theorem applies to every class that satisfies the hypotheses of Theorem 7.3 with η ≥ ℵ1, in every model.)

Then there is g: 𝒞_succ → ω1 such that 𝔾(𝒞)_g is not countably chromatic. So 𝔾(𝒞) has a subgraph of chromatic
number exactly ℵ1 and is not a host, and no restriction of it to a subfamily that satisfies the same three rules is.

*The labelling g.* Let P ∈ 𝒞_succ have top v and back-neighbourhood N = N_P(v).
- If N = ∅, put g(P) = 0.
- Otherwise let t_0 = min N, let w be the least vertex of P above t_0 with a nonempty back-neighbourhood in P (it
  exists, since v qualifies), and let m = min N_P(w).
- If t_0 < m and the interval [t_0 + 1, m) has order type ζ < ω1, put g(P) = ζ; otherwise g(P) = 0.

*The padding.* For Γ_1 ∈ 𝒞_succ with top t_0 and ζ < ω1, let Q_ζ(Γ_1) be Γ_1 followed by η isolated vertices at
t_0 + 1 + β (β < η), and then one vertex w adjacent to exactly {t_0 + 1 + β : ζ ≤ β < η}.
- Q_ζ(Γ_1) ∈ 𝒞: the isolated vertices come from (J_0) and (U).
- w comes from (J_η), applied to the continuous chain whose successor members end at the isolated vertices
  t_0 + 1 + β, β ∈ [ζ, η). This set has order type η (as ζ < ω1 ≤ η), and the limit members are unions, that is,
  initial segments.
- The padding vertices have empty back-neighbourhoods in every end-extension, since a back-neighbourhood is fixed by
  the initial segment.

*Proof.* Let f: 𝒞_succ → ω be arbitrary. We find an edge Γ ~ Γ′ with f(Γ) = f(Γ′) and g(Γ) ≠ g(Γ′).
1. For P ∈ 𝒞 put R(P) = {(f(Γ), g(Γ)) : P ⊏ Γ ∈ 𝒞_succ} ⊆ ω × ω1. It is nonempty by (J_0), and ⊆-nonincreasing
   along ⊑.
2. **A stable P* exists**, that is, one with R(P) = R(P*) for all P ⊒ P*. Otherwise (U) gives a ⊑-chain of length
   ω2 ≤ λ along which R strictly decreases cofinally often. But a strictly decreasing sequence of subsets of a set of
   size ℵ1 has length < ω2.
3. Let R* = R(P*). Put Bad = {n : exactly one ξ has (n, ξ) ∈ R*}, and let λ_n be that ξ. Bad is countable, so we can
   choose ζ ∈ ω1 ∖ {λ_n : n ∈ Bad}. Enumerate R* = {(n_i, ξ_i) : 1 ≤ i < η} with repetitions (|R*| ≤ ℵ1 ≤ η).
4. Build a continuous chain: Γ_0 = P*; Γ_1 ⊐ P* any member of 𝒞_succ, with t_0 = top(Γ_1); Γ_2 ⊐ Q_ζ(Γ_1) with
   (f, g)(Γ_2) = (n_1, ξ_1); Γ_{i+1} ⊐ Γ_i with (f, g)(Γ_{i+1}) = (n_i, ξ_i) for 2 ≤ i < η; unions at limits. Every
   step is possible because every node above P* has R = R*.
5. Let P′ = Γ_η + {top(Γ_{i+1}) : i < η} ∈ 𝒞_succ, by (J_η). Then **g(P′) = ζ**: the least back-neighbour of the top
   of P′ is t_0; between t_0 and w there are only isolated vertices, because Q_ζ(Γ_1) ⊑ P′; and
   min N(w) = t_0 + 1 + ζ.
6. P* ⊏ P′, so (f(P′), ζ) ∈ R*. Since ζ ≠ λ_n for n ∈ Bad, n := f(P′) ∉ Bad, and there is ξ ≠ ζ with (n, ξ) ∈ R*.
   This pair is (n_i, ξ_i) for some i ≥ 1. Then Γ_{i+1} ~ P′, with f(Γ_{i+1}) = n = f(P′) and
   g(Γ_{i+1}) = ξ ≠ ζ = g(P′). So f is not a proper colouring of 𝔾(𝒞)_g. ∎

So χ(𝔾(𝒞)_g) = ℵ1 exactly (referee C).

**Scope and consequences.**
- Theorem 7.6 is sharper than Proposition 7.4 in two ways: it needs no labels (the plain class 𝒞), and it uses only
  the joins that Theorem 7.3 itself needs.
- The η-joins that the lower bound needs already carry the attack. What they leak is a free ℵ1-ary choice made early
  in the chain (here, where the isolated stretch after t_0 ends), which g reads off the join vertex. The attack also
  uses the stabilisation of the *pairs* (colour, label).
- Theorem 7.6 covers the unrestricted η-join rule. It does not cover rules that allow joins only to chains of a
  special shape, for example rules that forbid free isolated stretches, or that require join sets to be spread in a
  way the column player can read (referee C). A host-compatible rule must stop the join from revealing a free choice
  made inside the chain, and must still allow the arbitrary extensions between consecutive chain members that the
  stabilisation of Theorem 7.3 needs. Whether any rule does both is open (Q15).

### 7.3 Resurrecting measurability

A *uniform* ultrafilter on a regular δ is one all of whose members have size δ; it contains every tail [β, δ).

**Lemma 7.7 (tail transfer). PROVED; a routine ultrafilter-limit argument (referee C).** Let W ⊆ V = W[G], with
G ⊆ P ∈ W generic over W. Let H ∈ W be a graph and θ a cardinal of W. Assume:
- (a) in V there is a ≤-decreasing sequence ⟨p_β : β < δ⟩ of elements of G, with δ a regular cardinal of V, that
  generates G: every q ∈ G has some p_β ≤ q;
- (b) in V, δ carries a uniform countably complete ultrafilter U;
- (c) H is C_θ in W.

Then H is C_θ in V. With θ = ω1^W, C1 transfers from W to V.

*Proof.*
1. Let f ∈ V, f: V(H) → θ. Take a P-name ḟ ∈ W with ḟ^G = f and 1 ⊩ ḟ: V(H) → θ̌.
2. For β < δ define f_β: V(H) → θ by f_β(u) = ξ if p_β ⊩ ḟ(ǔ) = ξ̌, and f_β(u) = 0 if p_β decides no value. Each
   f_β is defined in W from p_β and ḟ, so f_β ∈ W (the sequence ⟨f_β⟩ lies in V).
3. **Each value stabilises on a tail.** D_u = {q ∈ P : q decides ḟ(u)} is dense open and lies in W. Pick
   q ∈ G ∩ D_u, so q ⊩ ḟ(u) = f(u). By (a) some p_{β_u} ≤ q, and for β ≥ β_u, p_β ≤ q forces ḟ(u) = f(u), that is,
   f_β(u) = f(u).
4. By (c), in W each H_{f_β} has a proper colouring into ω. In V choose one, g_β ∈ W, for each β.
5. Put g(u) = the unique n < ω with {β : g_β(u) = n} ∈ U, which exists because U is countably complete.
6. **g is proper on H_f.** Let uv ∈ E(H) with f(u) ≠ f(v). The tail X = [max(β_u, β_v), δ) is in U. For β ∈ X,
   f_β(u) = f(u) ≠ f(v) = f_β(v), so uv ∈ H_{f_β} and g_β(u) ≠ g_β(v). If g(u) = g(v) = n, then
   {β : g_β(u) = n} ∩ {β : g_β(v) = n} ∩ X ∈ U is nonempty, a contradiction.
7. **ω1 is preserved (referee C).** δ carries a uniform countably complete ultrafilter, so it is regular and
   uncountable in V. For a name ẋ ⊆ ω, let p_{β_n} decide "n ∈ ẋ" and put β* = sup_n β_n < δ; then p_{β*} decides ẋ,
   so ẋ^G ∈ W. In the same way P adds no new < δ-sequences of ordinals. So ω1^W = ω1^V, and C_{ω1^W} in V is C1 in V.
   ∎

- **Examples of (a) with δ = κ.** Forcing with a normal tree of height κ (p_β is the node of the generic branch at
  level β). Add(κ, 1), with p_β = g↾β: some q ∈ G has dom q ⊇ β, so g↾β ∈ G, and each q ∈ G has bounded domain, so
  g↾β ≤ q for large β.
- **Variant. PROVED, same proof.** If instead H ∈ V is new, with H = ⋃_{β<δ} H_β where
  H_β = {e : p_β ⊩ e ∈ Ḣ} ∈ W and every H_β is C_θ in W, then H is C_θ in V: for uv ∈ H_f, uv ∈ (H_β)_{f_β} for a
  tail of β.

**Theorem 7.8 (resurrection reduction). PROVED, given Kunen 1978 and Lévy–Solovay; new as stated, a routine
reduction (referee C).** Let W ⊨ ZFC + 2^κ = κ⁺ with κ inaccessible, and let T ∈ W be a forcing such that |T| = κ, T
adds no new subsets of any β < κ, its generics are generated by decreasing κ-sequences as in Lemma 7.7(a), and
⊩_T "κ is measurable". Let H ∈ W be a graph on κ⁺ with χ^W(H) = κ⁺. Let 𝒞 ⊆ W be a set of forcings, each of size
< κ, and suppose H is C1 in W and in W^ℂ for every ℂ ∈ 𝒞. Let G be T-generic over W. Then in W[G]: κ is measurable,
2^κ = κ⁺, χ(H) = κ⁺, and ⊩_ℂ "H is C1" for every ℂ ∈ 𝒞.

*Proof.*
- **Measurability** is assumed.
- **2^κ = κ⁺.** There are at most |P(T)|^κ = (κ⁺)^κ = κ⁺ nice T-names for subsets of κ. (The source counted (κ^κ)^W
  names, which assumes that T is κ-c.c.; referee C's count needs no chain condition.)
- **κ⁺ is preserved**, since |T| = κ.
- **χ(H) = κ⁺.** Suppose p ⊩ ċ: κ⁺ → κ is proper. For each u pick p_u ≤ p and ξ_u with p_u ⊩ ċ(u) = ξ_u. The map
  u ↦ (p_u, ξ_u) takes ≤ κ values, and χ^W(H) > κ, so some edge uv has (p_u, ξ_u) = (p_v, ξ_v). Then p_u forces
  ċ(u) = ċ(v), a contradiction.
- **C1 after ℂ ∈ 𝒞.** Let K be ℂ-generic over W[G]. By the product lemma, K is ℂ-generic over W, G is T-generic over
  W[K], and W[G][K] = W[K][G]. κ is measurable in W[G][K] by Lévy–Solovay [LS67] (CITED). The κ-chain that generates
  G lies in W[G] ⊆ W[K][G], its members lie in T ⊆ W[K], and it generates G over W[K]. It has regular length κ there,
  and κ is measurable there, so it carries a uniform countably complete ultrafilter. H is C1 in W[K] by hypothesis,
  and Lemma 7.7 for W[K] ⊆ W[K][G] gives C1 in W[K][G] = W[G][K]. ∎

- **Existence of (W, T)** (CITED: Kunen [Ku78], the "Kunen trick"). Start with V_0 ⊨ GCH + κ measurable. Let V_1 be
  the Easton-support iteration that adds a Cohen subset to every inaccessible α < κ; over V_1, Add(κ, 1) preserves
  the measurability of κ. Kunen's forcing Q adds a homogeneous κ-Suslin tree T by initial segments; Q ∗ Ṫ has a
  dense <κ-closed subset of size κ, so Q ∗ Ṫ ≅ Add(κ, 1). Put W = V_1^Q. In W, κ is inaccessible and not weakly
  compact, T is κ-c.c., κ-distributive and of size κ, and ⊩_T "κ is measurable".
- **Use.** Let 𝒞 contain the small collapse products ℂ_{≤k}(s) of [D, §7.6] with the ω2 base. T is κ-distributive, so
  V_κ^W = V_κ^{W[G]}, and these products are the same sets in W and in W[G]. Then H satisfies hypotheses (i)–(ii) of
  [D, Thm 7.6] in W[G], and [D, Cor 7.7] gives Con(ℵ_{ω+1} is not a witness for ℵ1).
- **Strength.** A reduction only. It moves the host question to a model W in which κ is not measurable. Propositions
  7.9 and 7.10 show that W inherits the obstructions in shadow form.

**Proposition 7.9 (no resurrection after a matrix). PROVED.**
- **(a) (ZFC; folklore, [D, Lemma 8.5(e)]).** If κ carries a uniform countably complete ultrafilter U, then for every
  family ⟨z_a : a ∈ A⟩ of maps κ → ω, the small-agreement graph Γ (ab ∈ E(Γ) iff |{ξ : z_a(ξ) = z_b(ξ)}| < κ) has
  χ(Γ) ≤ ℵ0. *Proof.* Colour a by the n with z_a⁻¹(n) ∈ U. Two rows with equal colours agree on a set in U, which has
  size κ. ∎
- **(b) Transfer down (routine pigeonhole).** Let P ∈ W force that κ carries a uniform countably complete ultrafilter,
  and suppose P preserves "χ > κ" for graphs on κ⁺ in W. This holds when |P| ≤ κ or P is κ-centred (the pigeonhole of
  Theorem 7.8, over the centred pieces), and when P is <κ⁺-strategically closed. (Here, as in Cummings' Handbook
  chapter [Cu10], this means that player II wins the game of length κ⁺ with lower bounds at all limits < κ⁺; other
  conventions differ by one.) Then every small-agreement graph Γ ∈ W on κ⁺ rows has χ^W(Γ) ≤ κ.
  - *Proof.* An agreement set of size < κ in W still has size < κ in W^P, so E(Γ^W) ⊆ E(Γ^{W^P}). By (a),
    χ^{W^P}(Γ) ≤ ℵ0, so χ^W(Γ) ≤ κ by preservation. ∎
  - Example: forcing with P(κ)/I, for I countably complete and containing the bounded sets, whose quotient has a
    κ⁺-closed dense subset. No subsets of κ are added, so the generic is a uniform countably complete ultrafilter in
    the extension (referee C).
- **(c) Direct refutation of the matrix property at width κ (routine pigeonhole).** Let P ∈ W be κ-centred,
  P = ⋃_{i<κ} P_i with each P_i centred, and suppose P forces a uniform countably complete ultrafilter U̇ on κ, with
  κ regular in W^P. Then for every family of rows z_a: a × κ → ω (a < κ⁺) in W, the matrix property (M) of [Elc26]
  at width κ (as formalised in [D, §7.4]) fails in W, for any reply alphabet.
  - *Proof.* For a ≥ 1, pick t_a ∈ P and n_a < ω with t_a ⊩ (z_a↾{0} × κ)⁻¹(n_a) ∈ U̇, and i_a with t_a ∈ P_{i_a}.
    Label a by a code k_a ≥ 1 of (i_a, n_a), give row 0 the label 0, and take any replies. Let 1 ≤ b < a with
    k_b = k_a = (i, n). Then t_a and t_b have a common extension in P_i, which forces
    X = z_a⁻¹(n) ∩ z_b⁻¹(n) ∩ ({0} × κ) into U̇. So |X| = κ in W^P, and hence in W, since κ stays regular. So
    |J_ba| ≥ κ and no pair matches; row 0 has a unique label. ∎
- **Consequences.** The engine of [Elc26] at width κ cannot be followed by a resurrection of measurability through a
  forcing of size κ (Kunen's T), through Add(κ, λ) for λ ≤ 2^κ (κ-centred by Engelking–Karłowicz [EK65], since
  κ^{<κ} = κ), or through a <κ⁺-strategically closed forcing. In any (W, T) as in Theorem 7.8, (M) at κ already fails
  in W. So that route does not escape the refutation of [D, Prop 8.7]; it only moves it into W, with labels
  (centred piece, value) in place of U-majority labels.

**Proposition 7.10 (gap failures are inherited downward). PROVED; the proof is that of [D, Prop 6.4].** Let W ⊆ V
with κ measurable in V. Let H ∈ W have a proper colouring c ∈ W with values in (^κ2)^W (that is,
|V(H)|^W ≤ (2^κ)^W). For α < κ put H_α = {uv ∈ H : c(u)↾α ≠ c(v)↾α} ∈ W. Then:
- each H_α is the column graph H_{g_α} of g_α = c(·)↾α ∈ W, which takes at most (2^{|α|})^W < κ values; so
  χ^W(H_α) < κ;
- if χ^V(H) > σ for a cardinal σ < κ, then some α < κ has σ < χ^V(H_α) ≤ χ^W(H_α) < κ.

In particular, if H is a host in V, then for every σ < κ, W contains a map g: V(H) → θ with θ < κ and
σ < χ^W(H_g) < κ. So H fails C_θ in W for cofinally many θ < κ.

*Proof.* κ is a strong limit in W, since P(β)^W ⊆ P(β)^V. c is still a proper colouring in V with values in ^κ2. Run
the proof of [D, Prop 6.4] in V with this c: if every H_α had χ^V(H_α) ≤ σ, the U-limit of σ-colourings, for a
κ-complete U ∈ V, would colour H with σ colours. Colourings in W remain colourings in V, so
χ^W(H_α) ≥ χ^V(H_α). ∎

- **Consequence.** If G ∈ W is C_θ in W for every θ < κ, and |V(G)|^W ≤ (2^κ)^W, then every outer model in which κ is
  measurable has χ(G) ≤ ℵ0: each G_{c↾α} is countably chromatic in W, hence in V, and the U-limit colours G with ℵ0
  colours. No chain condition and no size bound on the forcing are needed.
- This is stronger than Corollary 5.10: it needs only C_θ for θ < κ, and it covers every outer model. The witnesses
  g_α = c(·)↾α of the failures already lie in W. So a pre-resurrection host must be built by an engine that leaves
  C_θ false at large θ < κ, for example one that adds columns for ω1-valued maps only.

**Proposition 7.11 (C1-transfer as a compactness question). PROVED; a reformulation (referee C).** Let M ⊆ V be
transitive with M^κ ⊆ M in V, and λ = κ⁺ = (κ⁺)^M. Let Comp(λ) say: every graph on λ with χ = ℵ1 has a subgraph on
≤ κ vertices with χ = ℵ1.
- (a) If V ⊨ Comp(λ), then every H ∈ M on λ that is C1 in M is C1 in V.
- (b) If some H ∈ M on λ is C1 in M but not in V, then some H_f (f ∈ V) has χ = ℵ1 while all of its subgraphs on ≤ κ
  vertices are countably chromatic; in particular Comp(λ) fails in V.

*Proof.*
- **Small subgraphs are seen alike.** A subgraph S of H on ≤ κ vertices lies in M by κ-closure. Every map from V(S)
  into an ordinal ≤ κ⁺ is a κ-sequence, so it lies in M, and M and V have the same cardinals ≤ κ⁺. So
  χ^M(S) = χ^V(S) (referee C; not only when the value is ≤ ℵ1).
- **(a)** Let f ∈ V with H_f not countably chromatic. Then χ(H_f) = ℵ1, because f properly colours H_f. By Comp(λ),
  H_f has a subgraph S on ≤ κ vertices with χ(S) = ℵ1. Then S ∈ M is a subgraph of H with χ^M(S) = ℵ1, contradicting
  C1 in M.
- **(b)** Take f with χ(H_f) = ℵ1. If a subgraph S of H_f on ≤ κ vertices had χ(S) = ℵ1, the same argument would
  contradict C1 in M. ∎

- **What it is.** Given C1 in M, "H is C1 in V" is equivalent to "no H_f (f ∈ V) is an (ℵ0, ℵ1)-incompact graph".
  Comp(λ) is a sufficient global hypothesis, much stronger than needed. CT adds nothing beyond the absoluteness of
  small subgraphs.
- **What it is not.** A global failure of Comp(κ⁺) does not give a no-go: it concerns some graph on κ⁺, not the
  graphs H_f of one particular H (referee C).

### 7.4 Small singularising forcings

**Proposition 7.12. PROVED; routine (referee C).** Assume GCH, let κ be measurable with a normal measure U, let H be a
graph on κ⁺ with χ(H) = κ⁺, and let c and H_α be as in Proposition 4.6. Then for U-almost all α, χ(H_α) = α⁺.
Let α be such, and let P_α be any α-centred forcing. Then:
- χ(H_α) = α⁺ in V^{P_α};
- so if H is C1 in V^{P_α}, then H_α is a graph with χ = α⁺ that is C1 in V^{P_α}, that is, a killer of α⁺ there with
  no subgraph of chromatic number ℵ1 at all.

*Proof.* χ(H_α) ≤ 2^α = α⁺ and, for U-almost all α, χ(H_α) > α, by steps 1–2 of Proposition 4.6 with U in place of
W. In V^{P_α}: the lower bound survives by the pigeonhole of Theorem 4.2 (a name for a proper map into α, decided
pointwise, gives a map in V into α × α, counting the centred pieces and the values; an edge with equal labels gives
compatible conditions that force equal colours). The upper bound is still given by c(·)↾α, and α⁺ is preserved by
the α⁺-c.c. C1 passes to subgraphs. ∎

- **Which P_α, and which U (referee C).** Prikry forcing at α needs α measurable, and Magidor forcing to cofinality ω1
  needs o(α) ≥ ω1. So "for U-almost all α" with these forcings needs U to concentrate on such α (o(κ) ≥ 2, resp.
  U = U(κ, ω1) as in §4.2). Both are α-centred, since their stem data lie in V_α. For an arbitrary α-centred P_α the
  statement holds as written.
- H_α has κ⁺ vertices, so it is not a host at α in the sense of §3. It is all that #1175 needs: with the interleaved
  collapses that make α = ℵ_ω (Prikry, as in [D, §7.6], where the same centredness pattern is used) or α = ℵ_{ω1}
  (Magidor, only sketched in §4.5), this is already the statement "ℵ_{ω+1}, resp. ℵ_{ω1+1}, is not a witness for ℵ1"
  in the small extension V^{P_α}.
- For P_α Magidor forcing and U = W, this is Proposition 4.6.

**Remark 7.13 (the widened target is not weaker).** Consider the target: a host at a measurable κ that stays C1 after
the small collapses of [D, §7.6] and after the small Prikry or Magidor forcings P_α at U-almost all α < κ.
- By Proposition 7.12, the second requirement already yields, for U-almost all α, a killer of α⁺ at the singular α
  in V^{P_α}. So it is at least as strong as the final statement at α, and not a simplification (referee C).
- In the proved direction, Theorem 4.2 turns C1 after the small Magidor forcings P_α, for W-almost all α, into C1
  after P_κ: (BASE) ⇒ (C_κ). The reverse direction is only the SKETCH of §4.8. (The source stated the reverse
  direction here; we have corrected it. Referee C did not check this sentence.)
- What is new is the viewpoint: the final graph is a column piece H_α of a host at a measurable above α, and κ is
  still measurable in V^{P_α}, since P_α is small.

## 8. The row game 𝔊_η

**The game** ([D, §7.4]). η is a singular strong limit with cf η = ω, GCH holds, and λ = η⁺. "Small" means of size
< η. The game has λ steps. Before step a < λ the set of coordinates is D_a = a × η. At step a, **Row** chooses a row
z_a: D_a → ω, and **Opponent** answers with a label k_a < η and a reply function u_a: D_a → ω1. For b < a the
*window* is J_ba = {j ∈ D_b : z_b(j) = z_a(j)}. The pair (b, a) is a *match* if k_b = k_a, |J_ba| < η and
u_b↾J_ba = u_a↾J_ba. Row wins a play if a match occurs at some step; Opponent wins if he survives all λ steps.
**(Q-Row)**: Row has a winning strategy. **(Q-Opp)**: Opponent has one.

By [D, §7.4] (a reduction with unchecked inputs, a SKETCH there), a winning strategy for Row would give a killer of
η⁺, for example of ℵ_{ω+1}. The facts of [D] used below: **F4** = [D, Thm 8.6, Step 3] (if χ(N_η) ≤ η, Opponent wins
with labels alone, whatever the replies); **F5** = [D, Thm 8.6, Step 2] (if χ(A(η, ν)) ≤ κ for cofinally many ν < η,
with κ < η, then χ(N_η) ≤ κ^ℵ0); **F8** = [D, Lemma 8.5(c)] (subgraphs of A(η, ν), ν < η, on at most η vertices are
countably chromatic). Referee C rechecked all three.

**CI_η.** There are injections ψ_a: a → η (a < λ) with |{c < b : ψ_a(c) ≠ ψ_b(c)}| < η for all b < a.

**Lemma 8.1 (realisation). PROVED modulo CI_η; new (referee C).** Assume CI_η, and let (f_a : 1 ≤ a < λ) be any
family in ^ηω. Let Row play, non-adaptively, z_a(c, ξ) = ⟨f_a(ψ_a(c)), f_a(ξ)⟩ for a ≥ 1, where ⟨·,·⟩: ω × ω → ω is a
pairing. If 1 ≤ b < a and f_b ~ f_a in N_η, then |J_ba| < η.

*Proof.* Let A = agree(f_a, f_b) and Δ = {c < b : ψ_a(c) ≠ ψ_b(c)}. If (c, ξ) ∈ J_ba, the second coordinate gives
ξ ∈ A, and for c ∉ Δ the first gives ψ_b(c) = ψ_a(c) ∈ A. So J_ba ⊆ (ψ_b⁻¹[A] ∪ Δ) × A. Since ψ_b is injective,
|ψ_b⁻¹[A]| ≤ |A|, so |J_ba| ≤ (|A| + |Δ|)·|A| < η whenever |A| < η. ∎

**Lemma 8.2 (□_η ⇒ CI_η). PROVED modulo the cited ρ-characterisation of □_η (referee C; the source labelled it
SKETCH).** Assume □_η, and take Todorcevic's ρ: [η⁺]² → η [To07] (quoted, not re-proved, and not read by us), with,
for α < β < γ < η⁺:
- (a) |{α < β : ρ(α, β) ≤ ν}| ≤ |ν| + ℵ0 for ν < η;
- (b) ρ(α, γ) ≤ max(ρ(α, β), ρ(β, γ));
- (c) ρ(α, β) ≤ max(ρ(α, γ), ρ(β, γ)).

Put ψ_β(α) = ⟨ρ(α, β), otp{α′ < α : ρ(α′, β) = ρ(α, β)}⟩, coded into η. Then the ψ_β witness CI_η.

*Proof.* The fibre {α′ < β : ρ(α′, β) = ζ} has size ≤ |ζ| + ℵ0 < η by (a), so the order type is < η, and ψ_β is
injective. Let β < γ and ζ > ρ(β, γ). For α < β: if ρ(α, β) = ζ, then (b) gives ρ(α, γ) ≤ ζ and (c) gives
ζ ≤ max(ρ(α, γ), ρ(β, γ)), so ρ(α, γ) = ζ; symmetrically, ρ(α, γ) = ζ implies ρ(α, β) = ζ. So the ζ-fibres of ρ(·, β)
and ρ(·, γ) below β coincide, and so do the order-type indices. Hence the disagreement set of ψ_β and ψ_γ is contained
in {α < β : ρ(α, β) ≤ ρ(β, γ)}, which has size < η by (a). ∎

(This is the argument of [D, Prop 8.8.2, Step 2] at width η.)

**Corollary 8.3 (the label layer). PROVED modulo CI_η.** Assume CI_η (and GCH, as in the game).
- (a) If χ(N_η) > η, one fixed sequence of rows beats every Opponent whose replies are constant within each row. So
  no labelling wins whatever the replies.
- (b) If χ(N_η) ≤ η, Opponent wins with labels alone (F4).

So under CI_η, "Opponent wins with labels alone" is equivalent to χ(N_η) ≤ η.

*Proof of (a).* Enumerate ^ηω, which has 2^η = η⁺ elements, as (f_a : 1 ≤ a < λ), and let Row play the rows of Lemma
8.1. Fold each row's constant reply into its label; this gives η × ω1 = η labels. If no match occurred, the folded
labels would differ on every N_η-edge f_b ~ f_a (by Lemma 8.1 the window is small, and equal folded labels give equal
replies on it). So they would be a proper η-colouring of N_η, contradicting χ(N_η) > η. ∎ (The extension to replies
that are constant within each row is referee C's.)

Lemma 8.1 settles only the label layer, that is, Opponents who ignore the replies. It does not touch the reply layer.

**Proposition 8.4 (above an ω1-strongly compact cardinal). PROVED; routine (referee C), after the first proof at limits
of measurables, [D, Cor 8.7.1].** Let η be a singular strong limit with cf η = ω. If some κ ≤ η is ω1-strongly
compact [BM14], then χ(A(η, ν)) = ℵ0 for every infinite ν < η, χ(N_η) ≤ 2^ℵ0 < η, and Opponent wins 𝔊_η with labels
alone.

*Proof.* Let X = ^ηω. There is a fine ω1-complete ultrafilter U on P_κ(X). For x ∈ P_κ(X), the subgraph of A(η, ν)
on x has fewer than κ ≤ η vertices, so it has a proper colouring c_x into ω (F8). Put c(v) = the n with
{x : c_x(v) = n} ∈ U, by ω1-completeness. For an edge uv, fineness puts {x : u, v ∈ x} in U, so c(u) ≠ c(v). So
χ(A(η, ν)) ≤ ℵ0, and the constant functions form an infinite clique. Then F5 with κ′ = ℵ0 gives
χ(N_η) ≤ ℵ0^ℵ0 = 2^ℵ0 < η, and F4 gives Opponent a win with labels alone. ∎

- **Example.** κ supercompact, GCH, η = κ^{+ω}: a singular strong limit of cofinality ω above an ω1-strongly compact
  cardinal. So (Q-Row) is not a theorem of ZFC + GCH, relative to a supercompact cardinal (or to an ω1-strongly compact
  cardinal with GCH). Row needs an L-like hypothesis.
- Here η need not be a limit of measurables, so this complements [D, Cor 8.7.1]. Both proofs show the same
  phenomenon.

**Remark 8.5 (a 2^ℵ0-clique in N_η; ZFC). PROVED** (referee C; also an observation of our coordinator). Write
η = ⋃_m P_m with the P_m disjoint, nonempty and of size < η, and let k(x) be the m with x ∈ P_m. Fix an injection
code: 2^{<ω} → ω, and for s ∈ 2^ω put z_s(x) = code(s↾(k(x) + 1)). If s ≠ t first differ at Δ, then z_s and z_t agree
exactly on ⋃_{m<Δ} P_m, which has size < η. So {z_s : s ∈ 2^ω} is a clique of size 2^ℵ0 in N_η, and χ(N_η) ≥ 2^ℵ0.
So the bound χ(N_η) ≤ 2^ℵ0 of Proposition 8.4 is sharp, and χ(N_η) is never ℵ0.

## 9. Where #1175 stands

- **Still open.** η⁺ for η a singular strong limit, of every cofinality (for example ℵ_{ω+1}, ℵ_{ω1+1}, ℵ_{ω2+1}
  under GCH). Our tools address cofinality ω ([D], through Lemma P″) and ω1 (§4); higher cofinalities are open (Q16).
  [D, §9(A)] said that "both cofinalities" (ω and ω1) are needed; that was imprecise, since a singular strong limit
  can have any regular cofinality below it (ℶ_{ω2} has cofinality ω2), and a refutation at ℵ1 needs killers at η⁺
  for all of them in one model ([D, (Q7)]). Nothing in this note decides the open case, in ZFC or in any model. The
  earlier open questions of [D, §9], (A), (B) and (Q1)–(Q8), stand.
- **The large-cardinal route.** [D, Thm 7.6] (Lemma P″) handles cofinality ω through Prikry forcing with collapses,
  from a host at a measurable that stays C1 after the small collapses. Corollary 4.7 handles cofinality ω1 through
  Magidor forcing, from (BASE): C1 after the small Magidor forcings. One candidate that would serve cofinalities ω
  and ω1 at once is a host at a measurable that stays C1 after the small collapses of [D, §7.6] and after the small
  Magidor forcings P_α (Theorem 4.2). Nothing here shows that such an object is necessary. By Proposition 7.12 the
  second requirement already contains killers at the α⁺. §7 lists what such an object cannot look like: no online or
  countable-lookahead columns (7.1), no tree of attempts with the standard join rule (7.6), and no escape by
  resurrecting measurability after a matrix (7.8–7.10). In a GCH model it must also satisfy Theorem 5.5.
- **The large-cardinal-free route.** It rests on (K) in L ([D, (Q2)]). Theorem 6.3 is the first step: in L the
  regular widths ω_n all have χ(A(ω_n, ω)) = ℵ1. The singular width ℵ_ω, where (K) lives, is untouched.
- **Specific models.** In the Eskew–Hayut model, all of [ℵ2, ℵ_{ω+1}] consists of witnesses for ℵ1 iff no flat graph
  has χ = ℵ2 (Corollary 5.7). In L, small killers are flat (Corollary 6.2).

**New questions.**
- **(Q9) (BASE).** Is there, at a measurable κ with o(κ) ≥ ω1 + 1, a graph H on κ⁺ with χ(H) = κ⁺ such that
  ⊩_{P_α} "H is C1" for W-almost all α? (Theorem 4.2 then gives C1 after P_κ.) With collapses, together with
  [D, (Q5)]?
- **(Q10) Coherent guiding generics.** Complete §4.5: Magidor forcing with interleaved collapses, with coherent guiding
  generics built by induction on o(α), and Radin forcing.
- **(Q11) The converse.** Write out §4.8, (C_κ) ⇒ (BASE), which would make Theorem 4.2 an equivalence.
- **(Q12) The singular width in L.** Is χ(A(ℵ_ω, ω1)) ≥ ℵ1 in L? By §6 it would follow from χ(lim← G_n) ≥ ℵ1.
- **(Q13) The Eskew–Hayut model.** Is there a flat graph with χ = ℵ2 there? Does "ℵ_{ω+1} is a witness" alone imply
  (G1) at ℵ2 there?
- **(Q14) The label layer.** Is CI_η a theorem of ZFC? In L, does some graph with χ = η⁺ map into N_η (equivalently,
  is χ(N_η) = η⁺)?
- **(Q15) Join rules.** Is there a join rule for trees of attempts that supports the lower bound of Theorem 7.3 but
  avoids the attack of Theorem 7.6?
- **(Q16) Higher cofinalities.** For η a singular strong limit of cofinality ω2 or more (for example ℶ_{ω2}), is there
  a reduction of the case η⁺ to a host at a measurable, like Lemma P″ of [D] for cofinality ω or Corollary 4.7 for
  cofinality ω1?

## 10. Novelty (as far as we found)

**Sources read tonight** (in addition to those of [D, §10]).
- Benhamou–Gitik [BG], arXiv:2009.12775 v3, Definitions 2.1–2.2 and Remark 2.3 (referee A). Gitik's Handbook chapter
  and Magidor 1978 were not read.
- Eskew–Hayut [EsHa24], TeX source: Main Theorem, Proposition `gch`, `up_sizes`, the subsection "Graph colorings"
  (referee B).
- Sh:347, scan of the published version, pp. 361–371 (referee B).
- Lambie-Hanson–Rinot [LHR17] and Rinot's 2013 preprint [Ri13] (TeX sources), Komjáth [Ko92] (OCR text layer), and an
  Oberwolfach report abstract (our p1175N and p1175game sessions; used only for orientation).

**Per result.**
- **Lemma 4.1:** not claimed as new. A variant of standard reduction arguments: Kunen's reductions [Ku80, Ch. VII §7],
  and the Łoś transfer of the Prikry/Magidor/Radin literature ([Gi10]; Cummings–Woodin [CW]).
- **Theorem 4.2, Propositions 4.3–4.4:** instances of Lemma 4.1, checked clause by clause; no novelty claimed beyond
  the statements. Proposition 4.6 and Corollary 4.7: new as consequences for #1175 as far as we found; their proofs
  are the ultrafilter limit of [D, Prop 6.4] and the usual pigeonhole.
- **Lemmas 5.1–5.4:** routine or known (5.3 is Komjáth 2002; 5.4 is in substance Yu/Lopez).
- **Theorem 5.5:** new in this form (referee B), an easy corollary.
- **Corollaries 5.6–5.7:** partly known. Eskew–Hayut's Foreman–Laver-type corollary is the size-restricted, induced
  ancestor, and Foreman–Laver [FL88] has the first instance. New as far as referee B knows: no restriction on the size
  of G (with non-induced subgraphs, the form #1175 needs), the extension through ℵ_ω and ℵ_{ω+1}, and (c), (d) and
  5.7.
- **Corollary 5.8:** standard. **Lemma 5.9, Corollary 5.10:** routine nice-name counting; the application is new
  but small.
- **Proposition 6.1, Corollary 6.2:** known in substance (Shelah [Sh:347, Thm 4.1] plus a routine induction); the
  size bound ℵ_{ω2} is a trivial improvement.
- **Theorem 6.3:** new as far as we found <!-- NOVELTY --> (searched: [Ko92], [EsHa24], [LHR17], [Ri13], [Sh:347]
  and the web; referee P2 knows no source). A classical source is not excluded. See the credit paragraph in §6.
- **Lemma 6.7:** a ♦-ladder argument in the style of [Sh:347]; novelty not assessed.
- **Proposition 7.1:** no reference found (referee C); elementary.
- **Lemma 7.2, Proposition 7.5:** elementary. **Theorem 7.3:** a standard stabilisation pattern, not found in this
  abstract form. **Proposition 7.4:** elementary, new in this form.
- **Theorem 7.6:** new; the most substantive new item of the obstruction part (referee C). The framework is ours.
- **Lemma 7.7:** routine (referee C). **Theorem 7.8:** new as stated, routine. **Proposition 7.9:** (a) folklore;
  (b), (c) routine pigeonholes. **Proposition 7.10:** its proof is [D, Prop 6.4]; a clean constraint.
  **Proposition 7.11:** a reformulation. **Proposition 7.12:** routine.
- **Lemma 8.1:** new (referee C), small and clean. **Lemma 8.2:** the standard ρ argument. **Proposition 8.4:**
  routine. **Remark 8.5:** an observation.

That is a search, not a proof of priority.

## 11. INDEPENDENT REVIEW

Six blind referee reports by Claude agents checked this package: four on the working notes behind it (A–D), then two
on this README itself (P1, P2). Referees A, B, C, P1 and P2 were Claude Opus 5.5 agents launched by our coordinator.
Report D was written by a referee subagent of the p1175N session, and its model is not recorded. Referees A–D saw
the source notes and the background files, not this README.
- **Report A**: p1175mag/review/REFEREE-1.md, on the reflection notes (§4).
- **Report B**: p1175ideas/review/REFEREE-7.md, on the column-spectrum and tree-of-attempts notes and on the L notes
  (§5; Proposition 6.1 and Corollary 6.2; §7.2). It checked Eskew–Hayut and Sh:347 at the source.
- **Report C**: p1175host/review/REFEREE-1.md, on the host notes and on two items of the row-game notes (§7, §8).
- **Report D**: a blind referee subagent on the tree-lifting notes (Theorem 6.3). Its report is not a separate file
  in our working folder; its verdicts and fixes are recorded in p1175N/STATUS.md, checkpoint 3, §3.1.
- **Report P1**: p1175e/review/REFEREE-P1.md, on this README (front matter, §1–§5, §9–§13, references) and on the
  submission text.
- **Report P2**: p1175e/review/REFEREE-P2.md, on this README, §6–§8.

| Item here | Report | Verdict | Fixes applied here |
|---|---|---|---|
| Lemma 4.1 | A | HOLDS | j definable; crit(j) > ω1; credit as a variant of standard reductions |
| Triangle-free variant of 4.1 | A | FIXABLE: needs (R2_fin) | stated under (R2_fin), as a SKETCH |
| Theorem 4.2 (P_κ ∈ M, π, (R1), (R2), Łoś, χ = κ⁺) | A | HOLDS | definition cited from [BG]; truncated sequence o(κ) := ω1; parenthetical on coherence clauses deleted |
| Propositions 4.3, 4.4 | A | HOLDS | — |
| §4.5 | A | plausible; gap: coherence of the guiding generics | kept as SKETCH, gap stated |
| Proposition 4.6 | A | HOLDS | hypothesis 2^α = α⁺ stated separately |
| Corollary 4.7 | A | FIXABLE (wording) | rewritten: no "⇒" from (C_κ); hypotheses of 4.6 added; "instance 2.1 does not apply" |
| §4.8 | A (its own sketch) | SKETCH | not claimed |
| Lemmas 5.1–5.4 | B | HOLDS | credits (Komjáth 2002; Yu/Lopez); 5.2 for every infinite θ |
| Theorem 5.5 | B | HOLDS | — |
| Corollary 5.6 | B | HOLDS in the Eskew–Hayut model; (EH\*) checked at source | Eskew–Hayut and Foreman–Laver credited |
| Corollary 5.7 | B (its own) | PROVED | "follows from", not "reduces to" |
| Corollary 5.8 | B | FIXABLE | hypothesis 2^{<θ} = θ, or the (σ, 2^{<θ}] form |
| Lemma 5.9, Corollary 5.10 | B | HOLDS | — |
| Proposition 6.1, Corollary 6.2 | B | HOLDS; Sh:347 Thm 4.1 checked at source | size qualifier in the third consequence |
| Theorem 6.3, Lemmas 6.4–6.6, inputs | D | HOLDS (every step) | fixes applied in the source: finite-ζ clique codes, node names, monotonicity step, "no homomorphism", labels |
| Lemma 6.7 | P2 only | HOLDS | label updated |
| Corollary 6.8 | — | immediate from 6.3 | — |
| End of §6 (PROVED remarks) | D | HOLDS (as amended by D) | — |
| Proposition 7.1 | C | HOLDS | (b) stated for every lookahead β(u) < u + ω1 |
| Lemma 7.2 – Proposition 7.5 | B | HOLDS | — |
| Theorem 7.6 | C | HOLDS (ZFC) | title "for the standard join rule" |
| Lemma 7.7 | C | HOLDS | line on the preservation of ω1 |
| Theorem 7.8 | C | HOLDS, given Kunen and Lévy–Solovay | count of names without κ-c.c. |
| Proposition 7.9 | C | HOLDS | strategic-closure convention; κ stays regular; P(κ)/I example qualified |
| Proposition 7.10 | C | HOLDS | precondition |V(H)|^W ≤ (2^κ)^W |
| Proposition 7.11 | C | HOLDS; a reformulation | presented as such; no no-go drawn from ¬Comp |
| Proposition 7.12 | C | FIXABLE | "a graph with χ = α⁺ and C1", not "a host at α"; U must concentrate on suitable α |
| Remark 7.13 | C (meta-remark) | correct; the sentence on Lemma 4.1 was not checked | rewritten in the proved direction |
| Lemma 8.1, Corollary 8.3 | C | HOLDS modulo CI_η | constant replies folded into labels |
| Lemma 8.2 | C | checks out modulo Todorcevic's ρ | upgraded from SKETCH |
| Proposition 8.4 | C | HOLDS | — |
| Remark 8.5 | C (its own) | PROVED | — |
| Use of [Sh:347, Thm 5.2] for [D, Cor 8.8.1(b)] | B | checked at source | §2 |

**Second round: reports P1 and P2 on this README.** Neither found an item that FAILS, and neither found a SKETCH
used as if proved. Verdicts by section, and what was fixed:
- **Front matter, §1–§3 (P1):** HOLDS. Fixed: "in a GCH model" for the necessary condition (R10); "of any
  cofinality" (R2); the Foreman–Laver hypothesis in §2 (R4).
- **§4 (P1):** HOLDS. Fixed: step 1 of Lemma 4.1 now proves ω1^{M[G]} ≥ ω1 (R1).
- **§5 (P1):** HOLDS. Fixed: the hypothesis 2^{<θ} ≤ θ in the opening sentence (R6); "non-induced" no longer listed
  as new in 5.6–5.7 (R5); Foreman–Laver from a huge cardinal, induced (R4).
- **§6 (P2):** HOLDS, including Lemmas 6.4–6.7, the hypotheses remark of Theorem 6.3 and Corollary 6.8. Fixed: the
  novelty marker of 6.3 replaced by "new as far as we found" with the sources searched (P2.1); [Sh:922] cited from
  its arXiv abstract (P2.2); Rinot's 2013 preprint given an entry, and the unreferenced names dropped (P2.3).
- **§7 (P2):** HOLDS. Fixed: the last sentence of the *Meaning* of 7.1 (P2.4); the summary of 7.6 in the Results
  list (P2.5).
- **§8 (P2):** HOLDS (8.1 and 8.3 modulo CI_η, 8.2 modulo [To07]).
- **§9 (P1):** fixed: "of every cofinality" and question (Q16) (R2); the large-cardinal route (R3).
- **§10 (P1):** HOLDS. Fixed: the 5.6–5.7 line (R5); the 6.3 line (P2.1).
- **§11–§12 (P1):** HOLDS. Fixed: the models of the referees and sessions are now stated consistently (R9).
- **§13 (P1):** HOLDS.
- **References (P1):** no invented reference found. Fixed: the [BG] title (R8); entries for [BDM86], [Ko88], [Ko24],
  [Ri15] (R7) and [Ri13] (P2.3).
- **Submission text (P1):** matches this README. Fixed: R2, R3, R5, R10, and P2.1, P2.5 where the same statements
  appear.

All required changes of P1 (R1–R10) and P2 (1–5) were applied. Their optional changes were not, except reference
details and typos: the Lévy–Solovay attribution (P1 O8); the cross-reference in §13 (O9); "Proposition 4.6" (O14);
the entries [EH68] and [To11], pages and editors for [Cu10], the appendix of [Je72], the journal version of [LHR17]
(O10); the indexing "1 ≤ k ≤ n + 1" and "the ω2 case" in 6.3 (P2 O2); the credits list of the submission (O16). The
label of Lemma 6.7 was updated to record P2's check.

**Not refereed.** Referees A–D saw only the working notes. P1 and P2 refereed this README in two parts; the fixes
above were applied after their reports and were not refereed again. Lemma 6.7 and the remark in Theorem 6.3 on the
hypotheses (♦(S_k) ⇒ 2^{ℵ_{k−1}} = ℵ_k, and the converse through [Sh:922]) were checked only by P2. These are AI
reviews; **no human has checked this package.**

## 12. WHAT IS MINE (authorship and AI disclosure)

All results labelled here as ours were found by Claude agents working for Nacho Mascort in Claude Code (Anthropic:
Claude Fable 5.2 and Claude Opus 5.5). Idea round 7 was Claude Fable 5.2. All other working sessions and referees
A, B, C, P1 and P2 were Claude Opus 5.5 agents launched by our coordinator, itself Claude Opus 5.5 (§11; the model of
report D is not recorded). **No human has checked them.**

**Ours:**
- **§4.** Lemma 4.1, Theorem 4.2, Propositions 4.3, 4.4 and 4.6, Corollary 4.7 and the sketch 4.5: the p1175mag agent
  (Claude Opus 5.5). (R2_fin), the converse sketch 4.8 and the gap in 4.5: referee A (Claude Opus 5.5).
- **§5.** Lemmas 5.1–5.4 (as statements; see credits), Theorem 5.5, Corollaries 5.6, 5.8, 5.10 and Lemma 5.9: our idea
  round 7 (Claude Fable 5.2). Corollary 5.7, the full-GCH remark and the fixes: referee B (Claude Opus 5.5).
- **§6.** Proposition 6.1 and Corollary 6.2: the coordinator (Claude Opus 5.5), from Shelah's theorem. Theorem 6.3,
  Lemmas 6.4–6.7, Corollary 6.8 and the remarks at the end of §6: the p1175N session (Claude Opus 5.5).
- **§7.** Lemma 7.2 – Proposition 7.5: idea round 7 (Claude Fable 5.2). Propositions 7.1, 7.9–7.12, Lemma 7.7, Theorems
  7.6 and 7.8, and Remark 7.13: the p1175host session (Claude Opus 5.5); the fixes and the extension of 7.1(b): referee
  C (Claude Opus 5.5).
- **§8.** Lemmas 8.1–8.2 and Proposition 8.4: the p1175game session (Claude Opus 5.5). The upgrade of 8.2, the
  constant-reply form of 8.3 and Remark 8.5: referee C; Remark 8.5 also in a note of the coordinator.
- **Questions (Q9)–(Q15):** collected from the working notes and the reports. (Q16): from referee P1's report.

**Not ours:**
- Kunen's reductions [Ku80] and the Kunen trick [Ku78]; the Łoś transfer of the Prikry-type literature ([Gi10];
  Cummings–Woodin); Magidor forcing [Ma78] in the presentation of Benhamou–Gitik [BG]; Lévy–Solovay [LS67]; Cummings'
  lifting and strategic-closure conventions [Cu10] and coherent guiding generics [Cu92].
- The Eskew–Hayut model, their graph theorem and their Foreman–Laver-type corollary [EsHa24]; Foreman–Laver [FL88].
- Komjáth's Thm 4 [Ko02] (Lemma 5.3); Yu/Lopez (the substance of Lemma 5.4); Ketonen [Ke72]; Engelking–Karłowicz
  [EK65]; Bagaria–Magidor [BM14].
- Shelah's [Sh:347, Thm 4.1 and §5] and the Ben-David–Magidor model [BDM86]; Sh:922; Jensen [Je72]; Todorcevic's ρ [To07].
- Everything credited in [D, §12].

**Writing.** Nacho Mascort directed the work. This text was written by Claude Opus 5.5 from the working notes and the
referee reports, with the referees' fixes applied. The fixes of reports P1 and P2 were applied by a further Claude
Opus 5.5 agent.

## 13. How to check, and scope

**What to check.**
- **4.1:** step 4, where the chosen r may lie outside j″P and (R2) supplies the common extension with j(q); step 1,
  ω1^{M[G]} = ω1.
- **4.2:** P_κ^V = P_κ^M literally (truncation o(κ) := ω1); the clause B ∩ κ ∈ ⋂ U(κ, ζ) in dom π; the three checks of
  t⁺ ≤ r.
- **4.6:** normality in step 2; α-centredness of P_α.
- **5.1–5.4:** the first-difference argument in 5.1; the disjoint union in 5.3; König in 5.4.
- **5.6:** the induction in (b), and which cases of (EH\*) it uses (n < m only).
- **6.1:** the singular step (cofinality ω1 gives χ = ℵ1 exactly).
- **6.4:** the club E and Claim 2 (no abort at guessed δ); Claim 3 (chains of length < μ ≤ θ⁺ have bounds).
- **6.5–6.6:** ι* < κ uses θ < cf κ; the parity argument in 6.6.
- **7.1:** step 4 of (a) (pigeonhole) and step 3 of (b) (injectivity on Bad_v).
- **7.6:** the padding and g(P′) = ζ; the choice of ζ outside the λ_n.
- **7.7:** stabilisation on tails, and the preservation of ω1.
- **7.9(c):** the common extension inside a centred piece.
- **8.1:** the inclusion J_ba ⊆ (ψ_b⁻¹[A] ∪ Δ) × A.
- **8.2:** the two inequalities behind "the ζ-fibres coincide".
- **Small cases:** n = 1 in 6.3 (the base K_{ℵ1} and one step, which is [D, Prop 8.8.2] without walks); η = ℵ1 in
  7.6 (the padding uses ζ < ω1 ≤ η); θ = ω in 5.2.

**Scope.**
- **Proved in ZFC:** 4.1 (as a lemma), 5.1–5.4, 5.8 (given the ultrafilter), 5.9–5.10, 7.1–7.7, 7.9(a), 7.11, 8.1
  (given CI_η), 8.5.
- **Under hypotheses:**
  - 4.2–4.4, 4.6–4.7: a coherent sequence of measures with o(κ) ≥ ω1 + 1 (4.3: o(κ) ≥ 2; 4.4: a measurable); 4.6 also
    needs 2^α = α⁺ for W-almost all α;
  - 5.5: GCH; 5.6–5.7: the Eskew–Hayut model (from a huge cardinal), or just (EH\*);
  - 6.1–6.2, 6.8: V = L; 6.3: ♦ on non-reflecting stationary S_k ⊆ E^{ω_k}_ω; 6.7: ♦(S) on a non-reflecting S;
  - 7.8: Kunen's (W, T), from a measurable; 7.9(b)–(c), 7.10: as stated; 7.12: GCH and a measurable;
  - 8.2: □_η, modulo the cited ρ; 8.3: CI_η and GCH; 8.4: an ω1-strongly compact cardinal ≤ η (example: a
    supercompact with GCH).
- **Sketch only, not claimed:** §4.5, §4.8, the triangle-free variant of 4.1.
- **Left out:** the informal Online Host Problem equivalence; the η⁺ instance of the source's lifting corollary;
  the Easton-lift reduction and its lower-bound transfer; the Δ-engine proposition; the compactness proposition on
  C1-reflection under strong compactness; the product and ideal lemmas of the p1175N notes after report D; all
  HOPE and HEURISTIC items of the sources.
- No Lean formalisation. No human check. **Nothing here settles #1175.**

## References

- [BDM86] S. Ben-David, M. Magidor, The weak □* is really weaker than the full □, J. Symbolic Logic 51 (1986),
  1029–1033 (reference [16] of [Ko24]).
- [BG] T. Benhamou, M. Gitik, Intermediate models in Magidor–Radin forcing, Part I, arXiv:2009.12775 (v3), Definitions
  2.1–2.2 and Remark 2.3.
- [BM14] J. Bagaria, M. Magidor, On ω1-strongly compact cardinals, J. Symbolic Logic 79 (2014), 266–278 (not read by
  us).
- [Cu10] J. Cummings, Iterated forcing and elementary embeddings, in: M. Foreman, A. Kanamori (eds.), Handbook of Set
  Theory, Springer, 2010, 775–883.
- [Cu92] J. Cummings, A model in which GCH holds at successors but fails at limits, Trans. Amer. Math. Soc. 329
  (1992), 1–39 (cited by referee A for coherent guiding generics; not read by us).
- [CW] J. Cummings, W. H. Woodin, Generalised Prikry forcings, unpublished manuscript (not read by us).
- [D] Our second follow-up: "Erdős Problem #1175, partial results (second follow-up to uepndq): the
  singular-successor case at κ = ℵ1, reductions and obstructions", EPAD submission zkbsha.
- [EH68] P. Erdős, A. Hajnal, On chromatic number of infinite graphs, in: Theory of Graphs (Tihany, 1966), Academic
  Press, 1968, 83–98.
- [EK65] R. Engelking, M. Karłowicz, Some theorems of set theory and their topological consequences, Fund. Math. 57
  (1965), 275–285.
- [Elc26] elcontemplador (with OpenAI Codex), Chromatic gaps with a fixed countable bound, research draft,
  31 Dec 2026, github.com/elcontemplador/erdos-1175-chromatic-gaps, commit 79693fd.
- [EsHa24] M. Eskew, Y. Hayut, Dense ideals, arXiv:2410.14359 (v1, 2024).
- [FL88] M. Foreman, R. Laver, Some downwards transfer properties for ℵ2, Adv. Math. 67 (1988), 230–238 (credited in
  [Sh:347, §5]; not read by us).
- [Gi10] M. Gitik, Prikry-type forcings, in: Handbook of Set Theory, Springer, 2010 (not read by us).
- [Je72] R. B. Jensen, The fine structure of the constructible hierarchy, with an appendix by J. Silver, Ann. Math.
  Logic 4 (1972), 229–308.
- [Ke72] J. Ketonen, Strong compactness and other cardinal sins, Ann. Math. Logic 5 (1972), 47–76 (not read by us).
- [Ko88] P. Komjáth, Consistency results on infinite graphs, Israel J. Math. 61 (1988), no. 3, 285–294 (known to us
  through secondary sources).
- [Ko92] P. Komjáth, The chromatic number of some uncountable graphs, in: Sets, Graphs and Numbers, Colloq. Math.
  Soc. János Bolyai 60, North-Holland, 1992, 439–444.
- [Ko02] P. Komjáth, Subgraph chromatic number, in: S. Thomas (ed.), Set theory: the Hajnal conference, DIMACS Ser.
  Discrete Math. Theoret. Comput. Sci. 58, Amer. Math. Soc., 2002, 99–106.
- [Ko24] P. Komjáth, The Erdős–Hajnal problem list, Bull. Symb. Logic (2025). [D] read the author's preprint of
  September 2024 (kope.web.elte.hu/html/p78.pdf); the problem numbers are those of the preprint.
- [KS88] P. Komjáth, S. Shelah, Forcing constructions for uncountably chromatic graphs, J. Symbolic Logic 53 (1988),
  696–707 [Sh:303].
- [Ku78] K. Kunen, Saturated ideals, J. Symbolic Logic 43 (1978), 65–76.
- [Ku80] K. Kunen, Set Theory: An Introduction to Independence Proofs, North-Holland, 1980, Ch. VII §7.
- [LHR17] C. Lambie-Hanson, A. Rinot, Reflection on the coloring and chromatic numbers, arXiv:1708.06929;
  Combinatorica 39 (2019), 165–214.
- [Lop26] J. Lopez (with OpenAI Codex), Chromatic interpolation for infinite graphs, v2.2, 28 Dec 2026,
  github.com/Javilop/erdos-739-chromatic-interpolation; EPAD submission 96a4h8 (#739).
- [LS67] A. Lévy, R. M. Solovay, Measurable cardinals and the continuum hypothesis, Israel J. Math. 5 (1967),
  234–248.
- [Ma78] M. Magidor, Changing cofinality of cardinals, Fund. Math. 99 (1978), 61–71 (not read by us).
- [Pr70] K. Prikry, Changing measurable into accessible cardinals, Dissertationes Math. 68 (1970).
- [Ri13] A. Rinot, Hedetniemi's conjecture for uncountable graphs, arXiv:1307.6841 (v1, 25 Jul 2013).
- [Ri15] A. Rinot, Chromatic numbers of graphs — large gaps, Combinatorica 35 (2015), no. 2, 215–233.
- [Sh:347] S. Shelah, Incompactness for chromatic numbers of graphs, in: A Tribute to Paul Erdős, Cambridge Univ.
  Press, 1990, 361–371.
- [Sh:922] S. Shelah, Diamonds, Proc. Amer. Math. Soc. 138 (2010), 2151–2161, arXiv:0711.3030.
- [To07] S. Todorcevic, Walks on ordinals and their characteristics, Progress in Math. 263, Birkhäuser, 2007 (not read
  by us).
- [To11] S. Todorcevic, Combinatorial dichotomies in set theory, Bull. Symbolic Logic 17 (2011), 1–72 (not read by
  us).
- [Bu99] Some of Paul's favorite problems, booklet circulated at the conference "Paul Erdős and his mathematics",
  Budapest, July 1999, item 7.92.
- Yi Yu, Zenodo 10.5281/zenodo.24733752 (1 Dec 2026) and 10.5281/zenodo.24803117 (3 Dec 2026).
- Our earlier work: EPAD uepndq (DOI 10.5281/zenodo.25843110; github.com/NachoSEO/erdos-1175-shift-graphs); EPAD
  mqun6j and 33786h (github.com/NachoSEO/erdos-results, folder p1175c).
- Formal Conjectures: `FormalConjectures/ErdosProblems/1175.lean`.

## License

- **Text** (this README): MIT License, Copyright (c) 2026 Nacho Mascort. See [`LICENSE`](LICENSE).
- **Code:** there is no code in this package.
- **Formal Conjectures excerpt** (the quoted `erdos_1175` statement): Copyright 2026 The Formal Conjectures Authors,
  Apache License 2.0.
