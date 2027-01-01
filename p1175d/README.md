# Erdős Problem #1175, partial results (second follow-up to uepndq): the singular-successor case at κ = ℵ1, reductions and obstructions

**Claim: partial. This does NOT settle #1175.** The open case is η⁺ for η a singular **strong limit** (ℵ_{ω+1}
under GCH; ℶ_ω⁺ in every model). It is not decided in ZFC, and nothing here decides it. A successor of a singular
cardinal that is not a strong limit, such as ℵ_{ω+1} with 𝔠 > ℵ_{ω+1}, consistently fails (Komjáth 2002 [Ko02],
Thm 3; also Theorem F, mqun6j).

**Update, 1 Jan 2027.** Komjáth 2002 [Ko02], Thm 3, with Land, already gives the consequences of our Theorem F at
κ = ℵ1 used here (every μ < 𝔠 fails, including ℵ_{ω+1} with 𝔠 > ℵ_{ω+1}), so the credits below now name it first.
See the Update in mqun6j (folder p1175c); Theorem F's distinct content is its graph and the "≥" result F3.

This note follows our submissions uepndq (shift graphs, Theorem S; DOI
[10.5281/zenodo.25843110](https://doi.org/10.5281/zenodo.25843110)) and mqun6j (Sierpiński graphs, Lemma B,
Theorem W, Theorem F; Lean follow-up 33786h).

**Why this case.**
- In elcontemplador's GCH model M, every cardinal μ fails as a witness for ℵ1 except possibly the successors η⁺ of
  singular cardinals η. Our blind AI review of their text found no error (§2).
- In models from Komjáth 2002 [Ko02], Thm 3, with Land (and in those of our Theorem F, mqun6j), every μ < 2^ℵ0 fails.
- Singular strong limits, such as ℶ_ω, exist in every model and lie above 2^ℵ0. So in every model, a refutation of
  #1175 at κ = ℵ1 needs a counterexample host at the successor of every singular strong limit.

This note collects what we proved about that case. Every result is labelled. Results we did not find are credited
where they are stated.

**Results.**
- **Proved (ZFC), §5.**
  - Theorem 5.2 (Yu; Lopez; **not ours**, reproduced with its proof). Let τ be a singular strong limit and
    χ(X) = τ⁺. Then X has subgraphs of chromatic number exactly τ, and of chromatic numbers cofinal in τ.
  - Theorem 5.3 (column form, with weaker arithmetic). If μ is singular, 2^{cf μ} ≤ μ and χ(G) = μ⁺, then G has a
    subgraph Y with ℵ0 < χ(Y) < μ.
  - Proposition 5.4 and Lemma 5.5 (blow-ups and dense gluing). χ(H × K_{ω1}) = ℵ1 whenever χ(H) ≥ ℵ1. More
    generally, disjoint sets with countably complete ideals that are densely joined along a triangle-free,
    uncountably chromatic pattern carry a triangle-free subgraph of chromatic number exactly ℵ1.
  - Lemma 5.6 (standard). A < θ-closed forcing does not change the chromatic number of a graph on θ vertices.
- **Proved (consistency, or under hypotheses), §6.**
  - Proposition 6.1 (□_μ + 2^μ = μ⁺, μ singular). Rinot's ladder graph, the canonical triangle-free
    (ℵ0, μ⁺)-chromatic graph, has subgraphs of every chromatic number κ ≤ μ. So it is never a counterexample.
    Proposition 6.2 sharpens this at ℵ1: guessing at the first ω ladder positions already yields such a subgraph.
  - Proposition 6.4 (κ measurable; routine). If σ < κ and σ < χ(G) ≤ 2^κ, then G has a subgraph Y with
    σ < χ(Y) < κ. Corollary 6.5 follows.
  - Lemma 6.6 and Corollary 6.7 (from a measurable). Prikry forcing keeps "no subgraph of chromatic number ℵ1"
    for graphs on κ⁺. So a measurable κ carrying a graph G on κ⁺ with χ(G) = κ⁺ and no subgraph of chromatic
    number exactly ℵ1 would give a model in which the successor of a singular strong limit is not a witness. We do
    not know whether such a measurable is consistent.
  - Lemma 6.8 (♦(S); **Shelah's proof**). Shelah's proof of Sh:347 Thm 4.1, run with ♦(S) on a stationary set in
    place of his guessing on a club. We record it for its scope remark; it is not new.
- **Reductions, §7.**
  - Under strong-limit arithmetic, a counterexample at η⁺ contains counterexamples at cardinals cofinal in η.
  - A proof that η⁺ is a witness contains the open "≥" problem (G1) at η⁺.
  - The lower-bound mechanism of [Elc26] at a singular width becomes a two-player game 𝔊_η. The link between
    the game and a construction is a sketch and is not claimed.
  - Theorem 7.6 (Lemma P″, from a measurable). Prikry forcing with interleaved collapses turns a measurable κ
    into ℵ_ω. It keeps a host's gap property if that property is indestructible under the small collapses (ω2-closed
    with the recommended ω2 base). So "ℵ_{ω+1} is not a witness" follows from the consistency of a host statement at
    a measurable. The implication is one-way.
- **Obstructions to methods, §8.**
  - The rectangular lemma (Lemma 8.3). Let |V(H)| = λ with cf λ > ω. If every two disjoint λ-sized vertex sets are
    joined by an edge, H has a subgraph of chromatic number exactly ℵ1.
  - The label-layer theorem (Theorem 8.6, ZFC). If question (K) on the small-agreement graphs A(μ,ν) has a
    positive answer below η (equivalently, χ(N_η) < η), the opponent wins 𝔊_η with labels alone. Then the matrix
    property (M_η), as we formalise [Elc26]'s mechanism in §7.4, fails for every choice of rows.
  - Where (K) holds:
    - at every limit of ω measurable cardinals, because χ(A(μ,ν)) = ℵ0 for measurable μ;
    - at ℵ_ω in the Eskew–Hayut "dense ideals" model (their theorem, checked in the TeX source);
    - at ℵ_ω in the Ben-David–Magidor model (from a supercompact), by Shelah's remark in [Sh:347] that Komjáth's
      problem list reports under Problem 41(A).
    - We do not know whether it holds in L or in M. Proposition 8.8.2 computes χ(A(ω2, ω)) = ℵ1 in L, but this
      gives no information about A(ℵ_ω, ν).
  - The matrix property of [Elc26] fails at every measurable width.
  - Dense gluing, blow-ups, disjunctive products and Rinot's graph are excluded as counterexamples.
- **Open questions, §9.** They name exactly what would close #1175 at κ = ℵ1.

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
number exactly μ has a triangle-free subgraph of chromatic number exactly κ? Subgraphs need not be induced.

- Such a μ is a **witness** for κ. Here κ = ℵ1 throughout, unless stated otherwise.
- The variant `threshold_formulation` asks the same for every graph with χ ≥ μ.

We write 𝔠 = 2^ℵ0.

## 2. State of the art (credits)

**Our earlier submissions.**
- **uepndq** (DOI 10.5281/zenodo.25843110; github.com/NachoSEO/erdos-1175-shift-graphs). Theorem S / S⁺ (ZFC):
  for regular uncountable κ and μ ≥ (κ^{<κ})⁺, the shift graph Sh_2(μ) has a triangle-free subgraph of chromatic
  number exactly κ. Corollary: shift graphs are never counterexamples.
- **mqun6j** (github.com/NachoSEO/erdos-results, folder p1175c; Lean follow-up 33786h).
  - Lemma B (blow-up lemma), Corollary B2 and Theorem W on Sierpiński graphs, all in ZFC.
  - Theorem F: consistently, with 𝔠 = λ⁺ for any uncountable λ, no uncountable μ < 𝔠 is a witness for ℵ1. It
    extends Komjáth–Shelah 1988, Thm 1, which is the case λ = ℵ1. This consequence for #1175 is already in
    Komjáth 2002 [Ko02], Thm 3, with Land (see mqun6j's Update).
  - Lemma R: if μ is a witness for κ, then every triangle-free graph with χ = μ has a subgraph with χ exactly κ.

**elcontemplador** (with OpenAI Codex), "Chromatic gaps with a fixed countable bound",
github.com/elcontemplador/erdos-1175-chromatic-gaps at commit 79693fd [Elc26].
- **Claims.**
  - Theorem B: for one regular uncountable θ, a set forcing over a GCH ground.
  - Theorem A: assuming Con(ZFC), one model M of ZFC + GCH in which, for every regular uncountable θ, a
    triangle-free graph G_θ has |G_θ| = χ(G_θ) = θ⁺, and every subgraph Y of G_θ has χ(Y) ≤ ℵ0 or χ(Y) = θ⁺.
  - It builds on the draft "Chromatic gaps at double successors under GCH" (WA), which [Elc26] describes as
    written by GPT-6.3 Astra in the project maintained by Ruth Wang.
- **Consequences** (their §9).
  - In M the threshold variant fails for every uncountable κ.
  - For a successor κ, a witness in M must be η⁺ with η singular and η⁺ > κ. For κ = ℵ1 the first candidate is
    ℵ_{ω+1}.
  - Their §10: their matrix property fails at singular strong-limit widths.
- **Our check.** A blind Claude Opus 5.5 referee read their numbered Markdown files and found **no error**.
  - It re-derived Theorem B (§§1–5).
  - The class iteration behind Theorem A (§§6–8) holds in outline; the proofs are compressed.
  - It refuted two gaps that an outside model had reported.
  - This is an AI review. Their text says it has had no human expert validation.

**DotCSV**, erdosproblemaday.com submission rrzjvv (site verdict PARTIAL).
- From an inaccessible limit of measurables: a model of ZFC + CH in which, for every uncountable κ, every graph
  with χ ≥ (2^{<κ})⁺ has a triangle-free subgraph of chromatic number κ. At κ = ℵ1 every μ ≥ ℵ2 is a witness, so
  ℵ_{ω+1} is consistently a witness.
- **Scope of what the site checked.** The site checked the one-stage engine, which from one measurable gives CH
  and the conclusion at μ = ℵ2. The iteration (§§5–7), which gives every μ ≥ ℵ2 and hence ℵ_{ω+1} and ℶ_ω⁺, was
  left unchecked by the site (verdict PARTIAL). Only our own blind AI referee checked it, and found it correct up
  to one cosmetic gap.
- Its §7 contains the König product and disjoint-palette steps that Lopez credits for his Lemma 3(b).

**Yi Yu**, Zenodo notes of 1 and 3 December 2026 (10.5281/zenodo.24733752, 10.5281/zenodo.24803117), for #739.
- Theorem. Let κ be singular, δ = cf κ, and μ^δ < κ for all infinite μ < κ. Then the following are equivalent:
  - G has a subgraph whose chromatic number lies in [κ, κ^δ];
  - the chromatic numbers of subgraphs of G below κ are cofinal in κ;
  - G has δ pairwise vertex-disjoint subgraphs of chromatic number κ.
- We read the statements and outline. The notes describe themselves as AI-reviewed, with no human peer review.

**Javi Lopez** (with OpenAI Codex), "Chromatic interpolation for infinite graphs", v2.2 (28 Dec 2026),
github.com/Javilop/erdos-739-chromatic-interpolation, EPAD submission 96a4h8 for #739. The site verified it as a
relative consistency result.
- **Lemma 3** ("lem:limit"). Let τ be singular.
  - (a) If χ(X) = τ, the chromatic numbers of induced subgraphs below τ are cofinal in τ.
  - (b) If τ is a strong limit and χ(X) = τ⁺, X has a subgraph with chromatic number τ.
  - Lopez credits (b) to Yu, and the closure facts to Komjáth 2002.
- **Proposition 2.** Interpolation at successor targets through eventually different codes. Its technique is
  the one behind Proposition 6.4.

**Komjáth.**
- [Ko88]: consistently, there is a graph with |X| = χ(X) = ℵ2 and no subgraph of chromatic number ℵ1.
- [Ko02], "Subgraph chromatic number": the set S(X) of uncountable chromatic numbers of subgraphs of X has every
  singular member as a limit point (Thm 4), and is closed at singular limit points (Thm 5).
  - Thm 3: for a closed set A of uncountable cardinals whose singular members are limits of A, a ccc forcing adds
    a graph X whose induced subgraphs have exactly the uncountable chromatic numbers in A; by its proof S(X) = A.
    With Land this gives the #1175 consequences of our Theorem F at ℵ1 (see mqun6j's Update).
- With Shelah, [KS88]: Thm 1, Thm 2 (with CH) and Thm 4. Thm 4: a K4-free graph with χ > 𝔠 has an uncountably
  chromatic triangle-free subgraph.
- [Ko24], "The Erdős–Hajnal problem list". It appeared in BSL in 2025; we read the author's preprint of September 2024.
  - Under Problem 41(A) it reports Shelah's remark in [Sh:347] on the model of Ben-David and Magidor [BDM86]: GCH
    holds there, and for every n ≥ 1, every graph on ℵ_{ω+1} whose subgraphs on at most ℵ_ω vertices have
    chromatic number ≤ ℵ_n itself has chromatic number ≤ ℵ_n.
  - That model is built from a **supercompact cardinal**. [Sh:347, §5, Thm 5.2] is the compactness result, which we
    cite below. (Identified by our referee in the author's preprint, p. 24.)

**Shelah, [Sh:347].**
- Thm 3.1, in L: large gaps at successor sizes.
- Thm 4.1, in L. Let G be a graph on a regular λ > ω with χ(G) ≥ θ ≥ ω, and χ(G↾α) < θ for all α < λ. Then G has
  a subgraph with chromatic number exactly θ.
- Thm 5.2: compactness at ℵ_ω in the Ben-David–Magidor model [BDM86]. This is the model that [Ko24] reports under
  Problem 41(A) (above). We have not matched the exact form of the property quoted there against §5 of the OCR
  scan, so Corollary 8.8.1(b) rests on Komjáth's quotation.

**Rinot**, "Chromatic numbers of graphs — large gaps" [Ri15].
- From □_λ + 2^λ = λ⁺ with λ singular: a graph of size and chromatic number λ⁺ whose subgraphs on fewer than λ⁺
  vertices are countably chromatic (Thm 3.1).
- Cor 3.5: if 0^♯ does not exist, the same holds at every singular strong limit λ.

**Lambie-Hanson–Rinot** [LHR17].
- Lemma 2.10, credited to D. Soukup: these C-sequence graphs are triangle-free.
- Thm B(2): GCH + □(λ⁺) with λ singular gives an (ℵ0, λ⁺)-chromatic graph of size λ⁺.

**Eskew–Hayut**, "Dense ideals" [EsHa24], arXiv:2410.14359 v1 (18 Oct 2024). We checked the statements below in
the TeX source.
- **Notation.** They write EH(κ,ρ) for the graph on functions κ → ρ, two of which are joined when they agree on fewer
  than κ points.
- **Main Theorem** (label thm:dense-ideals-everywhere; 56 in the arXiv HTML numbering). If θ is huge, there is a
  generic extension in which θ stays inaccessible and V_θ satisfies "for every regular μ there is a normal ideal I
  on μ⁺ with P(μ⁺)/I ≅ B(Col(μ, μ⁺))". By their Proposition "gch", this hypothesis gives GCH below ℵ_ω.
- **Theorem "up_sizes"** (68 in the HTML numbering). Under that hypothesis, for a < b ≤ c + 1 there is a uniform
  ultrafilter U on ω_c with |ω_a^{ω_c}/U| = ω_b.
- **The graph theorem.** It is the theorem after their Erdős–Hajnal theorem in the subsection "Graph colorings",
  about 73 in the HTML numbering. Under the same hypothesis, χ(EH(ω_m, ω_n)) = ω_{n+1} for all n ≤ m < ω.
  - The upper bound colours f by [f]_U, with U as in up_sizes. Two functions in the same class agree on a set in U,
    which has size ω_m.
  - We checked this argument. We did not check the proofs of their Main Theorem or of up_sizes.
- **Two statements we have not read at the source.**
  - That the computation addresses Todorcevic's BSL 2011 survey, Problem 8.17. This is reported only.
  - That Komjáth (Colloq. Math. Soc. J. Bolyai 60, 1992, 439–444) showed χ(EH(ω2, ω)) to be independent of
    ZFC + GCH.

**Ground results at κ = ℵ1.**
- **J. Land** (for #740): a ZFC graph of chromatic number ℵ1 whose triangle-free subgraphs are all countably
  chromatic. So ℵ1 is not a witness.
- **Juan Beltran** (EPAD 7mjpvq, VERIFIED): Land's construction works for every successor κ. Every limit μ is
  never the least witness, and the least witness, if any, is a successor ≥ κ⁺.
- **Daniel Seijo** (EPAD eeam0i, for #739) and **Ruth Wang** (Lean; GCH; triangle-free host): ℵ2 is
  consistently not a witness.

## 3. Notation and two elementary facts

- **Graphs.** Graphs are simple. "Subgraph" means a not necessarily induced subgraph, G[A] is the induced
  subgraph on A, and χ is the chromatic number.
- **Ordinals.** For a regular λ, E^λ_ρ is the set of ordinals below λ of cofinality ρ. For a set C of ordinals,
  acc(C) is the set of its accumulation points and nacc(C) = C ∖ acc(C). C(i) is the i-th element of C in its
  increasing enumeration.
- **Killer.** A *killer* of μ is a graph G with χ(G) = μ and no triangle-free subgraph of chromatic number exactly
  ℵ1. So μ is a witness for ℵ1 iff μ has no killer.
- **Flat.** G is *flat* if every triangle-free subgraph of G is countably chromatic.
- **Columns.** For g: V(G) → X, the *column graph* G_g = (V(G), {uv ∈ E(G) : g(u) ≠ g(v)}) is a spanning
  subgraph of G. A *countable column* of g is a map f: V(G) → ω such that f(u) = f(v) implies g(u) = g(v) on every
  edge uv. Equivalently, it is a proper colouring of G_g by ω colours.
- **Small-agreement graphs.** For cardinals ν ≤ μ, A(μ,ν) is the graph on all functions μ → ω in which f ~ g iff
  |{ξ : f(ξ) = g(ξ)}| < ν. So A(μ,μ) = EH(μ,ω). For a singular η, N_η = ⋃_{ν<η} A(η,ν): f ~ g iff they agree on
  fewer than η coordinates.
- **M** is elcontemplador's model (§2).

**Fact 3.1.**
- (a) Let ν be a cardinal. Every subgraph Y of G with χ(Y) ≤ ν is a subgraph of G_g for some g: V(G) → ν.
- (b) Hence G has a subgraph of chromatic number exactly ℵ1 iff some g: V(G) → ω1 has no countable column.
- (c) If G is triangle-free, G is a killer of χ(G) iff every g: V(G) → ω1 has a countable column. For any G, that
  condition implies that G is a killer of χ(G), provided χ(G) ≠ ℵ1.

*Proof.*
- (a) Extend a proper colouring of Y by ν colours to V(G) arbitrarily, and call it g. Every edge of Y joins
  vertices with different g-values, so Y ⊆ G_g.
- (b) If Y has χ(Y) = ℵ1, take g as in (a) with ν = ℵ1. Then ℵ1 ≤ χ(G_g) ≤ ℵ1, since g is a proper colouring of
  G_g, so g has no countable column. Conversely, if g: V(G) → ω1 has no countable column, then G_g is a subgraph
  with ℵ0 < χ(G_g) ≤ ℵ1.
- (c) Every subgraph of a triangle-free graph is triangle-free, so (c) follows from (b). ∎

**Fact 3.2.** Let G be a killer and Y ⊆ G a subgraph with uncountable chromatic number. Then Y is a killer of χ(Y),
because every subgraph of Y is a subgraph of G. ∎

## 4. Map at κ = ℵ1

A *witness* is a μ such that every graph of chromatic number μ has a triangle-free subgraph of chromatic number
exactly ℵ1.

| Candidate witness μ for κ = ℵ1 | What is known | Who |
|---|---|---|
| μ = ℵ1 | Not a witness, in ZFC. | Land; Beltran |
| limit μ | Never the least witness. | Beltran |
| μ = ℵ2 | Independent, relative to a measurable. | DotCSV (positive); Komjáth 1988, Seijo, Wang, Komjáth 2002 [Ko02] Thm 3, Theorem F (negative) |
| θ⁺, θ regular uncountable | All fail at once in M (GCH). Each also fails in a model of Komjáth 2002 [Ko02], Thm 3, and in a Theorem F model. | elcontemplador (our blind review: no error found); Komjáth 2002 [Ko02], Thm 3; also Theorem F |
| η⁺, η singular, η⁺ < 𝔠 possible | Each fixed one fails consistently, with 𝔠 > η⁺. Then η is not a strong limit. | Komjáth 2002 [Ko02], Thm 3; also Theorem F |
| η⁺, η a **singular strong limit** (every singular η under GCH; ℶ_ω in every model) | **Not decided in ZFC.** Consistently a witness (DotCSV, resting on the iteration the site left unchecked). As far as we found, no model is known in which one fails. A counterexample must contain counterexamples at cardinals cofinal in η (§7.1). It is not Rinot's graph (§6.1), cannot contain a dense gluing along a triangle-free pattern (§5) and cannot be triangle-free and rectangular (§8.3). There are conditional routes from a measurable (§6.6, §7.6). | DotCSV; Yu, Lopez; this note |
| every uncountable μ < 𝔠, at once | Consistently none is a witness, with 𝔠 = λ⁺ for any uncountable λ. | Komjáth 2002 [Ko02], Thm 3, with Land; also Theorem F; λ = ℵ1 is KS88 Thm 1 |
| μ ≥ 𝔠 with ¬CH | No failure known. | — |
| all μ ≥ ℵ2, at once | Consistently all are witnesses (CH, large cardinals), resting on the iteration the site left unchecked. | DotCSV |
| under V = L | Graphs on a regular λ whose initial segments are countably chromatic have exactly ℵ1-chromatic subgraphs. | Sh:347 Thm 4.1 |

- By Beltran, the least witness, if any, is a successor. So a model with no witness for ℵ1 needs only every
  successor μ to fail.
- In M the only successors not known to fail are the η⁺ with η singular, all of them strong limits.
- In every model, ℶ_ω⁺ is such a successor, and it lies above 𝔠.

**Host classes that are never counterexamples at κ = ℵ1.**
- **Earlier results:**
  - shift graphs (uepndq);
  - graphs containing K_{ℵ1} (the site's clique lemma, via [ER60]);
  - the Sierpiński graphs of B2 and Theorem W (mqun6j).
- **New here:**
  - graphs containing H × K_{ω1}, or a half blow-up of H, for some triangle-free H with χ(H) ≥ ℵ1 (5.4, 5.5.1);
  - graphs containing a dense gluing as in Lemma 5.5, with K triangle-free;
  - disjunctive products in which some factor is triangle-free and uncountably chromatic (5.4.1);
  - triangle-free graphs containing a set W with cf|W| > ω on which every two disjoint |W|-sized sets are joined by
    an edge (8.3);
  - under □_μ + 2^μ = μ⁺, Rinot's ladder graph at μ⁺, and any graph containing it (6.1, 6.2).

## 5. Proved (ZFC)

### Lemma 5.1 (disjoint pieces; first step of Lopez's Lemma 3(b), also in Yu)

Let τ be an infinite cardinal and χ(X) = τ⁺. Then there are τ⁺ pairwise disjoint sets W ⊆ V(X) with
χ(X[W]) = τ⁺.

*Proof.*
- **The sets.** Fix a proper colouring c: V(X) → τ⁺ and injections d_β: β → τ for β < τ⁺. For α < τ⁺ and s < τ,
  put W_{α,s} = {v : c(v) > α, d_{c(v)}(α) = s}.
- **One s for each α.** For fixed α, the vertices with c(v) ≤ α use at most |α + 1| ≤ τ colours. So the rest,
  ⋃_{s<τ} W_{α,s}, has chromatic number τ⁺. A union of τ sets that each induce chromatic number ≤ τ has chromatic
  number ≤ τ. So some s(α) gives χ(X[W_{α,s(α)}]) = τ⁺.
- **Pigeonhole.** One value s equals s(α) for τ⁺ many α. Those sets W_{α,s} are pairwise disjoint: a vertex v in
  W_{α,s} ∩ W_{α′,s} with α ≠ α′ would give d_{c(v)}(α) = d_{c(v)}(α′), contradicting injectivity. ∎

### Theorem 5.2 (Yu; Lopez, Lemma 3; ZFC; not ours)

Let τ be singular, δ = cf τ, and let τ_j (j < δ) be increasing cardinals cofinal in τ with τ_j^δ < τ. Such τ_j exist
whenever σ^δ < τ for cofinally many σ < τ, for example when τ is a strong limit. If χ(X) = τ⁺, then:
- (a) for every σ < τ, X has a subgraph Y with σ < χ(Y) < τ;
- (b) X has a subgraph with chromatic number exactly τ.

*Proof* (Lopez's argument, checked by us).
- **Pieces.** By Lemma 5.1, take pairwise disjoint Z_i (i < δ) with χ(X[Z_i]) = τ⁺.
- **Codes.** By König's theorem, |∏_{j<δ} τ_j⁺| > Σ_{j<δ} τ_j = τ. So a proper colouring of X[Z_i] by τ⁺ colours
  can be composed with an injection into ∏_j τ_j⁺. This gives a proper colouring of X[Z_i] by vectors.
- **Coordinate graphs.** Let Z_{i,j} keep the edges of X[Z_i] whose two vectors differ at coordinate j.
  - Then χ(Z_{i,j}) ≤ τ_j⁺ < τ, since coordinate j is a proper colouring of Z_{i,j}.
  - Every edge lies in some Z_{i,j}, because the vectors at its ends differ.
- **One coordinate is large.** Suppose χ(Z_{i,j}) ≤ τ_i for every j, with proper colourings φ_j into τ_i. Then
  v ↦ ⟨φ_j(v)⟩_{j<δ} properly colours X[Z_i] with τ_i^δ < τ colours, a contradiction. So some j(i) has
  τ_i < χ(Z_{i,j(i)}) < τ.
- **(a).** Given σ, take i with τ_i ≥ σ and Y = Z_{i,j(i)}.
- **(b).** The disjoint union of the Z_{i,j(i)} (i < δ), with no edges between pieces, is a subgraph of X. Its
  chromatic number is sup_i χ(Z_{i,j(i)}) = τ. ∎

**Credit.**
- The singular-target statement, with disjoint witnesses, is in Yu's notes.
- Lopez states and proves it in this form, credits Yu, and credits Komjáth [Ko02, Thms 4–5] for the closure facts.
- He also says his route used the product and disjoint-palette steps of DotCSV (rrzjvv, §7).
- We reproduce the proof because everything in §7 depends on it.

### Theorem 5.3 (column form; ZFC)

Let μ be singular with 2^{cf μ} ≤ μ, and let χ(G) = μ⁺. Then G has a subgraph Y with ℵ0 < χ(Y) < μ. Equivalently,
for some cardinal ν < μ, some g: V(G) → ν has no countable column.

*Proof.*
- **Codes.** Let δ = cf μ and fix cardinals μ_j (j < δ) cofinal in μ. Fix a proper colouring c: V(G) → μ⁺. By
  König, |∏_j μ_j⁺| > μ, so there is an injection e: μ⁺ → ∏_j μ_j⁺. Put g_j(v) = e(c(v))(j), a map into
  μ_j⁺ < μ.
- **If every g_j had a countable column.** Let f_j be one for each j, and put f(v) = ⟨f_j(v)⟩_{j<δ} ∈ ω^δ.
  Suppose uv is an edge with f(u) = f(v). Then g_j(u) = g_j(v) for every j, so e(c(u)) = e(c(v)) and
  c(u) = c(v), which is impossible. So f is proper, with 2^δ ≤ μ < μ⁺ colours, a contradiction.
- **Conclusion.** So some g_j has no countable column, and Y = G_{g_j} has ℵ0 < χ(Y) ≤ μ_j⁺ < μ.
- **The equivalence** follows from Fact 3.1(a). ∎

**Remarks.**
- This is the product argument of Theorem 5.2 with countable colourings. The arithmetic needed drops from
  "strong limit" to 2^{cf μ} ≤ μ, which holds at every singular μ under GCH. The conclusion is weaker: one
  uncountable chromatic number below μ, not a cofinal set of them.
- In Theorem F's models with 𝔠 > ℵ_ω, the hypothesis fails at μ = ℵ_ω. That is consistent with ℵ_{ω+1} failing
  there.

### Proposition 5.4 (blow-up; ZFC)

Let H be a graph with χ(H) ≥ ℵ1. Let H × K_{ω1} be the categorical product: its vertices are the pairs (v,ξ) with
v ∈ V(H) and ξ < ω1, and (v,ξ) ~ (w,ζ) iff v ~ w in H and ξ ≠ ζ. Then:
- χ(H × K_{ω1}) = ℵ1;
- H × K_{ω1} is triangle-free if H is.

Consequently, no killer contains a copy of H × K_{ω1} with H triangle-free and χ(H) ≥ ℵ1. In particular, no killer
contains the full blow-up H[ℵ1], in which (v,ξ) ~ (w,ζ) whenever v ~ w.

*Proof.*
- **Upper bound.** The projection (v,ξ) ↦ ξ is a homomorphism onto K_{ω1}.
- **Triangle-free.** The projection (v,ξ) ↦ v is a homomorphism into H.
- **Lower bound.** Let c: V(H) × ω1 → ω. For each v, the fibre {v} × ω1 is uncountable, so some colour n_v occurs
  at two points (v,ξ), (v,ξ′) of it. Let v ~ w with n_v = n_w, and let (w,ζ) have colour n_w. Then ζ differs
  from ξ or from ξ′, and that gives an edge with both ends coloured n_v. So if c is proper, v ↦ n_v is a proper
  colouring of H with ω colours, which is impossible. ∎

**Corollary 5.4.1 (disjunctive products).** Let H_n (n < ω) be graphs. Let ⊕_n H_n be the graph on ∏_n V(H_n) in
which x ~ y iff x(n) ~ y(n) in H_n for some n. Suppose some H_m is triangle-free with χ(H_m) ≥ ℵ1, and
∏_{n≠m} V(H_n) has at least ℵ1 elements. Then ⊕_n H_n is not a killer.

*Proof.* Pick distinct p_ξ ∈ ∏_{n≠m} V(H_n) for ξ < ω1. Send (v,ξ) to the point with coordinate v at m and p_ξ
elsewhere. This embeds H_m[ℵ1] as a subgraph. Apply 5.4. ∎

(This rules out the natural "product of gap graphs" host, such as the disjunctive product of elcontemplador's
G_{ℵ_n}.)

### Lemma 5.5 (dense gluing; ZFC; the ℵ1 form of our Lemma B with an arbitrary pattern)

Let K be a graph with χ(K) ≥ ℵ1. Let A_v (v ∈ V(K)) be pairwise disjoint subsets of V(G), each carrying a proper
ideal I_v closed under countable unions, and let g: ⋃_v A_v → ω1. Assume the following: for every edge vw of K,
every I_v-positive X ⊆ A_v and every I_w-positive Y ⊆ A_w, some edge xy of G has x ∈ X, y ∈ Y and g(x) ≠ g(y).

Let H be the graph on ⋃_v A_v whose edges are the edges xy of G with x ∈ A_v, y ∈ A_w, vw ∈ E(K) and
g(x) ≠ g(y). Then χ(H) = ℵ1, and H is triangle-free if K is.

*Proof.*
- **Triangle-free.** The map x ↦ v for x ∈ A_v is a homomorphism H → K.
- **Upper bound.** g properly colours H.
- **Lower bound.** Let d: ⋃_v A_v → ω.
  - A_v is I_v-positive and I_v is closed under countable unions. So some n_v makes d⁻¹(n_v) ∩ A_v I_v-positive.
  - If vw ∈ E(K) and n_v = n_w, the hypothesis gives an H-edge inside one colour class of d.
  - So if d is proper, v ↦ n_v properly colours K with ω colours, which contradicts χ(K) ≥ ℵ1. ∎

Proposition 5.4 is the case A_v = {v} × ω1, with I_v the countable sets and g the second coordinate.

**Corollary 5.5.1 (half blow-up).** Let H be triangle-free with χ(H) ≥ ℵ1, and ≺ a linear order of V(H). Let B be
the graph on V(H) × ω1 with (v,c) ~ (w,d) iff v ~ w in H, v ≺ w and c > d. Then B is triangle-free and
χ(B) = ℵ1. So no killer contains a copy of B.

*Proof.* Apply Lemma 5.5 with K = H, A_v = {v} × ω1, I_v the countable subsets of A_v, and g(v,c) = c.
- **Density.** Let v ≺ w be adjacent, and let X ⊆ A_v and Y ⊆ A_w be uncountable. Take (w,d) ∈ Y, and then
  (v,c) ∈ X with c > d. This is an edge of B whose g-values differ.
- **Conclusion.** Every edge of B has different g-values, so the graph H of Lemma 5.5 is B itself. ∎

### Lemma 5.6 (preservation; ZFC; standard)

Let θ be regular, P a < θ-closed forcing, and K a graph (in V) on θ vertices. Then χ(K) is the same in V and in
V^P. In particular, if K has a subgraph Y on θ vertices with χ(Y) = ℵ1 in V, then χ(Y) = ℵ1 still holds in V^P.

*Proof.*
- χ cannot increase, since colourings in V remain colourings. P preserves cardinals ≤ θ, so the value stays
  the same cardinal.
- **No new colourings.** Let p0 force that ċ: θ → ρ is a proper colouring of K. Build a decreasing sequence
  ⟨p_ξ : ξ < θ⟩ below p0 with p_{ξ+1} ⊩ ċ(ξ) = d(ξ). At limits ξ < θ, < θ-closure gives a lower bound.
- **d is proper.** Then d ∈ V. For an edge {ξ, ζ} with ξ < ζ, the condition p_{ζ+1} forces ċ(ξ) = d(ξ),
  ċ(ζ) = d(ζ) and ċ(ξ) ≠ ċ(ζ). So d(ξ) ≠ d(ζ), and d is a proper ρ-colouring of K in V. ∎

## 6. Proved (consistency, or under hypotheses)

### 6.1 Rinot's ladder graph

**Setting.** Let μ be singular, λ = μ⁺, and assume □_μ and 2^μ = μ⁺. Rinot [Ri15, Thm 2.2] gives a sequence
⟨C_α : α < λ⟩ and a set G ⊆ acc(λ) with the properties below. The sequence also has coherence properties, which
are used only for the upper bounds.
- C_α is a club in α of order type ≤ μ, for every limit α < λ.
- **(5)** Let ⟨A_i : i < μ⟩ be cofinal subsets of λ and D ⊆ λ a club. Then some δ ∈ G has otp(C_δ) = μ and
  min(C_δ) ∈ D, and for every i < μ some β ∈ D has C_δ(i) < β < C_δ(i+1) ∈ A_i.

**The graph.** Put C•_δ = {α ∈ nacc(C_δ) : min(C_α) > sup(C_δ ∩ α)}. The graph R has vertex set G and an edge
{α, δ} (α < δ) iff α ∈ C•_δ.
- [Ri15, Thm 3.1]: χ(R) = |R| = μ⁺, and every subgraph on fewer than μ⁺ vertices is countably chromatic.
- [LHR17, Lemma 2.10, credited to D. Soukup]: R is triangle-free.
  - *Proof.* Let α < β < δ be a triangle. Then α ∈ C_β gives min(C_β) ≤ α. And α ∈ C_δ ∩ β, with β ∈ C•_δ,
    gives min(C_β) > sup(C_δ ∩ β) ≥ α. ∎

**Proposition 6.1 (Rinot's graph interpolates).** In this setting, R has a subgraph of chromatic number exactly κ
for every infinite cardinal κ ≤ μ. So R, and every graph containing it, is never a killer, for any target κ ≤ μ.

*Proof.*
- **The subgraph.** Fix h: λ → κ with every fibre cofinal in λ. Put g(α) = h(C_α(1)) and H = R_g. Then
  χ(H) ≤ κ.
- **Setup.** Let θ < κ, and suppose ψ: G → θ is a proper colouring of H.
  - For an index i = (n, ξ) ∈ θ × κ, let H_i = {α ∈ G : ψ(α) = n, g(α) = ξ} and M_i = {min(C_α) : α ∈ H_i}.
    Call i *large* if M_i is unbounded in λ.
  - Let S be the set of colours n with exactly one large index (n, ξ_n). Since |S| ≤ θ < κ, pick
    ξ* ∈ κ ∖ {ξ_n : n ∈ S}.
  - There are at most κ < λ indices that are not large, so some β0 < λ bounds all their M_i.
  - For large i, let f_i(ζ) = min{α ∈ H_i : min(C_α) > ζ} and A_i = rng(f_i).
  - Let A* = h⁻¹(ξ*). Let D be a club of ordinals β > β0 with f_i[β] ⊆ β for every large i.
- **The guessed vertex.** Enumerate the large indices at positions 1 ≤ ι < μ, and apply (5) with A* at position
  0, the A_i at their positions, and λ at the other positions. This gives δ ∈ G with min(C_δ) ∈ D and
  C_δ(1) ∈ A*, so g(δ) = ξ*.
- **A second large index.** Let n0 = ψ(δ).
  - Since min(C_δ) ∈ D lies above β0, the index (n0, ξ*) is large.
  - By the choice of ξ*, n0 ∉ S. So n0 has a second large index (n0, ξ′) with ξ′ ≠ ξ*, at some position ι.
- **The monochromatic edge.** (5) gives β ∈ D with C_δ(ι) < β < α := C_δ(ι+1) ∈ A_{(n0,ξ′)}.
  - Write α = f_{(n0,ξ′)}(ζ). Since f[β] ⊆ β and α > β, we get ζ ≥ β.
  - So min(C_α) > ζ ≥ β > C_δ(ι) = sup(C_δ ∩ α). As α ∈ nacc(C_δ), this gives α ∈ C•_δ.
  - So {α, δ} is an edge of R. It is also an edge of H, since g(α) = ξ′ ≠ ξ* = g(δ). But ψ(α) = n0 = ψ(δ),
    a contradiction.
- **Conclusion.** So χ(H) = κ, and H is triangle-free because R is. ∎

The argument is Rinot's proof of his Claim 3.1.1, with the extra index A* steering the column value.

### 6.2 Fixed-position guessing at ω positions already gives an ℵ1-subgraph

For δ ∈ G, let S_δ = C•_δ ∩ {C_δ(k+1) : k < ω}, and let X_S be the subgraph of R with the edges {α, δ} (α < δ)
such that α ∈ S_δ.
- X_S is triangle-free, because R is.
- Every vertex has at most ℵ0 smaller X_S-neighbours. So χ(X_S) ≤ ℵ1, by a greedy colouring along the ordinals.
- Let **(5)_ω** be (5) for sequences ⟨A_k : k < ω⟩ and positions k + 1 < ω, with otp(C_δ) ≥ ω in place of
  otp(C_δ) = μ. It follows from (5) by padding with A_i = λ.

**Proposition 6.2.** Let ⟨C_α⟩ and G be any sequence and set as in 6.1 that satisfy (5)_ω. Then χ(X_S) = ℵ1.

*Proof.*
- **Setup.** Let h: G → ω and H_n = h⁻¹(n).
  - If {min(C_α) : α ∈ H_n} is unbounded in λ, put f_n(ζ) = min{α ∈ H_n : min(C_α) > ζ} and A_n = rng(f_n).
    Otherwise put A_n = λ.
  - Fix β0 above the bounded sets of minima, and let D be the club of β > β0 with f_n[β] ⊆ β for every n
    with unbounded minima.
- **The guess.** (5)_ω gives δ ∈ G. Put n = h(δ). Then min(C_δ) ∈ D lies above β0, so H_n has unbounded minima.
  Hence α := C_δ(n+1) ∈ A_n, say α = f_n(ζ), and some β ∈ D has C_δ(n) < β < α.
- **The edge.** f_n[β] ⊆ β gives ζ ≥ β, so min(C_α) > β > C_δ(n) = sup(C_δ ∩ α). Hence α ∈ C•_δ, and α ∈ S_δ.
  Since α ∈ H_n, h(α) = n = h(δ). So h is not proper on X_S. ∎

**Corollary 6.3.** Assume □_μ + 2^μ = μ⁺ with μ singular.
- (a) R is a triangle-free graph with χ(R) = μ⁺ that is not a killer. Its subgraphs on at most μ vertices are
  countably chromatic ([Ri15, Thm 3.1]; μ⁺ is regular). So all of its ℵ1-chromatic subgraphs, X_S among them,
  have μ⁺ vertices.
- (b) After any < μ⁺-closed forcing, χ(R) = μ⁺ and χ(X_S) = ℵ1 still hold (Lemma 5.6). So R is still not a killer.
- (c) In any model in which (5)_ω holds for its sequence, R is not a killer (Proposition 6.2). A forcing that turns
  R into a killer must therefore destroy (5)_ω. It must also give a new proof of χ(R) = μ⁺, since Rinot's proof
  uses (5).
- (d) **In M.** Assume what [Elc26] states and our review checked in outline: M is a cardinal-preserving
  class-forcing extension of a model of V = L, and M satisfies GCH.
  - □_μ holds in the ground [Je72], and it is upward absolute to outer models with the same μ⁺. Clubs, order
    types and coherence are absolute.
  - So M satisfies □_μ + 2^μ = μ⁺ at every singular μ. Rinot's graph exists at μ⁺ in M, and it is not a killer.
  - This uses only the statements of [Elc26] about M, not their proofs.

### 6.4 Proposition M (κ measurable)

**Proposition 6.4.** Let κ be measurable, σ < κ a cardinal, and G a graph with σ < χ(G) ≤ 2^κ. Then G has a
spanning subgraph Y = G_g, with g taking fewer than κ values, such that σ < χ(Y) < κ.

*Proof* (the referee's version, which needs no ultrapower).
- **Codes.** Fix a proper colouring c: V(G) → 2^κ, reading each colour as a function κ → 2. For an edge uv, let
  δ(uv) < κ be the first coordinate at which c(u) and c(v) differ.
- **The pieces.** For α < κ, let H_α keep the edges with δ < α. Then v ↦ c(v)↾α properly colours H_α, so
  H_α = G_{g_α} with g_α(v) = c(v)↾α, and χ(H_α) ≤ 2^{|α|} < κ.
- If some H_α has χ(H_α) > σ, take Y = H_α.
- **Otherwise.** Choose proper colourings f_α: V(G) → σ of the H_α. Let U be a κ-complete nonprincipal
  ultrafilter on κ, and let h(v) be the value that f_α(v) takes for U-almost all α. It exists since σ < κ.
- **h is proper.** Let uv be an edge with δ(uv) = β. For every α > β, f_α(u) ≠ f_α(v), and (β, κ) ∈ U.
  So h(u) ≠ h(v).
- **Conclusion.** h is a proper σ-colouring of G, contradicting χ(G) > σ. ∎

**Remarks.**
- The proof uses only two facts: κ is a strong limit, and κ carries a uniform σ⁺-complete ultrafilter. It never
  forces, so Y and χ(Y) are computed in V.
- Our blind referee rated it **correct but routine for an expert**. It is the scheme of Lopez's Proposition 2 (codes
  that are eventually different, spanning subgraphs X_i), with an ultrafilter limit in place of Lopez's colouring
  of the eventually-different graph. It is the regular, measurable analogue of the step "1 ⇒ 2" in Yu's theorem.

**Corollary 6.5 (the referee's).** Let κ be measurable, κ ≤ ν < 2^κ, and χ(G) = ν⁺. Then G has a subgraph with
chromatic number exactly κ. It is triangle-free if G is.

*Proof.*
- By Lemma 5.1, take pairwise disjoint Z_i (i < κ) with χ(G[Z_i]) = ν⁺ ≤ 2^κ.
- Take cardinals σ_i cofinal in κ. Proposition 6.4 gives Y_i ⊆ G[Z_i] with σ_i < χ(Y_i) < κ.
- The disjoint union of the Y_i, with no edges between pieces, has chromatic number κ. ∎

**Consequence at measurable targets.** Let κ be measurable. Then κ⁺ is a witness for κ (not for ℵ1) iff every graph
with χ = κ⁺ has a triangle-free subgraph with χ ≥ κ.
- Such a subgraph has χ = κ, or χ = κ⁺, in which case Corollary 6.5 applies with ν = κ < 2^κ.
- So at measurable targets only the "≥" half (G1) is left. This does not move the case κ = ℵ1.

### 6.6 Lemma P′ (Prikry forcing keeps width-ℵ1 columns)

**Lemma 6.6.** Let κ be measurable and G a graph on κ⁺ with χ(G) = κ⁺ such that every g: V(G) → ω1 has a countable
column. Let c be generic for the Prikry forcing of a normal measure on κ. Then in V[c]:
- κ is a singular strong limit of cofinality ω, and κ⁺ is unchanged;
- χ(G) = κ⁺;
- every g: V(G) → ω1 in V[c] still has a countable column. So G has no subgraph of chromatic number exactly ℵ1,
  and κ⁺ is not a witness for ℵ1.

*Proof.* We use the standard facts on Prikry forcing [Pr70]:
- conditions are pairs (s, A) with s a finite increasing sequence (the stem) and A a measure-one set;
- two conditions with the same stem are compatible;
- the Prikry property: every statement is decided by a direct extension (s, B), with B ⊆ A;
- no bounded subsets of κ and no new cardinals are added, and cf κ = ω in V[c].

The first bullet is standard.
- **χ(G) = κ⁺.**
  - Suppose p forces that ḣ: V(G) → κ is proper. For each v choose q_v ≤ p deciding ḣ(v) = ζ_v, with stem s_v.
  - The map v ↦ (s_v, ζ_v) takes κ values. Since χ(G) = κ⁺ in V, some edge uv has (s_u, ζ_u) = (s_v, ζ_v).
  - q_u and q_v have the same stem, so they are compatible. A common extension forces ḣ(u) = ḣ(v), a
    contradiction.
- **Columns.**
  - Let ġ be a name with ⊩ ġ: V(G) → ω1. Take a stem s and a vertex v. Use the Prikry property once for each
    γ < ω1, and intersect the ω1 measure-one sets, which is possible since ω1 < κ. This gives a measure-one set
    A^v_s such that (s, A^v_s) decides ġ(v) as some γ(s, v) < ω1.
  - In V, g_s(v) = γ(s, v) is a map V(G) → ω1, so it has a countable column f_s.
  - In V[c], given v, the conditions (s, A) with A ⊆ A^v_s are dense. So the generic filter contains one, whose
    stem is c↾n for some n. Then (c↾n, A^v_{c↾n}) belongs to the generic filter too, so g(v) = g_{c↾n}(v). Let
    n(v) be the least such n.
  - Put f(v) = (n(v), f_{c↾n(v)}(v)) ∈ ω × ω. Let tv be an edge with f(t) = f(v), and n = n(t) = n(v). Then
    f_{c↾n}(t) = f_{c↾n}(v), so g_{c↾n}(t) = g_{c↾n}(v), that is, g(t) = g(v). So f is a countable column of g.
- **Conclusion.** The last clause follows from Fact 3.1(b). ∎

**Corollary 6.7.** Call (Q_meas) the statement: "κ is measurable, and some graph G on κ⁺ has χ(G) = κ⁺ and no
subgraph of chromatic number exactly ℵ1". If ZFC + (Q_meas) is consistent, so is ZFC + "for some singular strong
limit η of cofinality ω, η⁺ is not a witness for ℵ1".

*Proof.* Apply Lemma 6.6 with η = κ. By Fact 3.1(b), the hypothesis of 6.6 is the second half of (Q_meas). ∎

**What (Q_meas) requires.**
- By Proposition 6.4 applied for each σ < κ, G must contain subgraphs with uncountable chromatic numbers cofinal in κ. By
  hypothesis none of them has a subgraph of chromatic number ℵ1, so they are gap graphs.
- Proposition 8.7 shows that the engine of [Elc26] cannot produce them at a measurable width.
- Theorem F's engine stays below 𝔠, and a measurable lies above 𝔠.
- **Whether (Q_meas) is consistent is open.**
- Corollary 6.7 gives one singular successor that fails, not all of them.
- Theorem 7.6 (Lemma P″) is the version with interleaved collapses. It lands on ℵ_{ω+1}, at the cost of an
  indestructibility hypothesis on the host.
- Singular strong limits of uncountable cofinality (such as ℶ_{ω1}) are not reached by Prikry forcing at all.

**Note on a retracted claim.** The naive version of Lemma 6.6, with countable columns for all maps into every ν < κ,
has an inconsistent hypothesis (Theorem 5.3 in V[c], or Proposition 6.4 in V). This is why 6.6 is stated for
maps into ω1 only.

### 6.8 Lemma D (Shelah's proof of Sh:347 Thm 4.1, with ♦ on a stationary set)

**Not ours.** The proof below is Shelah's proof of [Sh:347, Thm 4.1]: the same set B(τ) (the least neighbour
below the interval in each guessed colour class), the same recursion F(τ) = min(θ ∖ F[B(τ)]), the same cross-edge
argument and the same intervals. The only change is that ♦(S) on a stationary set replaces the guessing on a club
of his Lemma 4.2, with θ = ℵ1 and a σ-bound on the intervals. We record it for the scope remark that follows.

**Lemma 6.8.** Let λ be regular uncountable and S ⊆ λ stationary, and let ⟨g_γ : γ ∈ S⟩ be a ♦(S)-sequence of
functions g_γ: γ → ω. That is, for every h: λ → ω, the set {γ ∈ S : h↾γ = g_γ} is stationary. Let:
- X be a graph on λ with no subgraph of chromatic number exactly ℵ1 (for example, a triangle-free killer);
- C ⊆ λ a club;
- σ a cardinal such that X↾[γ, next_C(γ)) has chromatic number ≤ σ for every γ ∈ C.

Then there is a stationary S′ ⊆ S ∩ C such that X↾Δ has chromatic number ≤ ℵ0·σ, where
Δ = ⋃{[γ, next_C(γ)) : γ ∈ S′}.

*Proof.*
- **The map F.** Let τ ∈ [γ, next_C(γ)) with γ ∈ S ∩ C. Let B(τ) consist of, for each m < ω, the least
  X-neighbour τ′ < γ of τ with g_γ(τ′) = m, if there is one. For other τ, let B(τ) = ∅. Define F: λ → ω1 by
  recursion, with F(τ) = min(ω1 ∖ F[B(τ)]).
- **The colouring h.** F properly colours X_F, so χ(X_F) ≤ ℵ1. Since X_F ⊆ X and X has no subgraph of chromatic
  number ℵ1, X_F has a proper colouring h: λ → ω. Let S′ = {γ ∈ S ∩ C : g_γ = h↾γ}, which is stationary.
- **Cross edges.** Let τ ∈ [γ, next_C(γ)) with γ ∈ S′, and let τ′ < γ be an X-neighbour of τ.
  - Suppose h(τ′) = h(τ) = m. Then g_γ(τ′) = m, so B(τ) contains some τ″ ≤ τ′ with h(τ″) = g_γ(τ″) = m.
  - F(τ) ≠ F(τ″), so τ″τ is an edge of X_F with h(τ″) = h(τ), a contradiction.
- **Conclusion.** Colour τ ∈ Δ by h(τ) together with its colour in a proper σ-colouring of its interval. ∎

**Scope.**
- If 2^μ = μ⁺ with μ singular, ♦(S) holds for every stationary S ⊆ E^{μ⁺}_{≠cf μ} [Sh:922]. So Lemma 6.8 applies
  at λ = μ⁺ in every GCH model.
- For hosts whose vertices lie in E^λ_{cf μ}, the usual vertex set of ladder graphs, it applies but colours only a
  nonstationary part of V(X): the relevant part of Δ misses acc(C).
- Heuristically, then, what gives Sh:347 Thm 4.1 its force in L is the ♦*-type guessing on a club of δ in
  [Sh:347, Lemma 4.2(c)], used with Lemma 4.3, and not plain ♦ on a stationary set.

## 7. Reductions

### 7.1 Counterexamples at singular strong-limit successors contain counterexamples below

**Corollary 7.1 (of Theorem 5.2).** Let μ be singular, with σ^{cf μ} < μ for cofinally many σ < μ (for example, a
strong limit). Let G be a killer of μ⁺.
- (a) For every ℵ0 ≤ σ < μ, G has a subgraph Y with σ < χ(Y) < μ, and Y is a killer of χ(Y) (Fact 3.2). G also
  contains a killer of μ.
- (b) If every cardinal in some interval (σ, μ) is a witness for ℵ1, then μ⁺ is a witness. If μ is a witness,
  so is μ⁺.
- (c) If 2^ℵ0 < ℵ_ω, then a killer of ℵ_{ω+1} contains killers of ℵ_n for infinitely many n.

*Proof.*
- (a) is Theorem 5.2 with Fact 3.2, and (b) follows from (a).
- (c): by Hausdorff's formula, ℵ_n^{ℵ0} = ℵ_n·2^{ℵ0} < ℵ_ω, so (a) applies at μ = ℵ_ω. Every cardinal in
  (ℵ1, ℵ_ω) is some ℵ_n. ∎

So a counterexample host at η⁺ must have the large gaps (χ = ℵ_n with no triangle-free ℵ1-chromatic subgraph) inside
it, cofinally often. In M every ℵ_n (n ≥ 1) fails, so (b) gives nothing there.

### 7.2 Elcontemplador's gap property cannot hold at a singular width

**Corollary 7.2 (of Theorem 5.3).** Let θ be singular with 2^{cf θ} ≤ θ (for example, any singular θ under GCH).
Then no graph G has both χ(G) = θ⁺ and the property (S)_θ of [Elc26]: every subgraph Y with χ(Y) ≤ θ is countably
chromatic.

Their §10 shows that their *matrix property* fails at singular strong-limit widths. This shows that the target
property itself fails at every such width, by any method. So their Theorem A cannot be extended to singular θ,
and a killer at a singular successor cannot be a gap graph of their kind.

### 7.3 The positive direction contains the open "≥" problem

By Lemma R (mqun6j): if μ is a witness for ℵ1, then no graph with χ = μ is flat. So a proof that some η⁺ is a
witness, in ZFC, under GCH or in M, contains:
- **(G1) at η⁺:** no flat graph has chromatic number η⁺. This is the infinite form of the Erdős–Hajnal question
  that [EH85] call unsolved.
- **(G2):** triangle-free interpolation down to ℵ1.

What is known about flat graphs:
- they contain no K_{ℵ1} ([ER60]: K_{ℵ1} contains a triangle-free ℵ1-chromatic graph);
- if χ > 𝔠, they contain K4 ([KS88, Thm 4]; see also §8.9);
- Land's flat graph has χ = ℵ1, and Theorem F's flat graphs have χ < 𝔠;
- as far as we found, no flat graph with χ > 𝔠 is known in any model.

### 7.4 The row game 𝔊_η (a model of the lower-bound mechanism; the link to a construction is not claimed)

**Parameters.** Let η be a singular strong limit with cf η = ω, and λ = η⁺. Our notes assume GCH. The theorems in
§8 about the game use only that η is a strong limit of countable cofinality.

**The game.** It has λ steps. Before step a, the coordinates are D_a = a × η, so D_1 = {0} × η ⊆ D_b for every
b ≥ 1.
- At step a, **Row** chooses z_a: D_a → ω.
- **Opponent** answers with a label k_a < η and replies u_a: D_a → ω1.
- For b < a, the *window* is J_ba = {j ∈ D_b : z_b(j) = z_a(j)}.
- **Opponent loses at step a** if some b < a has k_b = k_a, |J_ba| < η and u_b↾J_ba = u_a↾J_ba (a *match*).
- Row wins a play if a match occurs.

**The matrix property (M_η).** For a fixed family of rows ⟨z_a : a < λ⟩, every assignment
a ↦ (k_a < η, u_a: D_a → ω1) has a match. This is (M) of [Elc26] at width η, with replies in ω1.

**Why the game.**
- In [Elc26, §§4–5], the proof of χ(G_θ) = θ⁺ at a regular θ starts from a condition that forces a colouring
  h: θ⁺ → θ. From it, a recursion of length θ⁺ in the ground model produces, at each step, a label (the colour of
  a new top) and replies (the values at that top of the scheduled maps g_ξ). The recursion avoids matches with
  earlier steps, and the prepared matrix (M) gives the contradiction.
- For target ℵ1 only, the replies may lie in ω1.
- Our notes observe that the row z_a is first used at step a. So rows may be chosen adaptively, which is a strategy
  for Row in 𝔊_η.

**Reduction (SKETCH, not claimed).** A winning strategy for Row should give, by a construction modelled on
[Elc26, §§1–5] at η, a forcing extension with a killer of η⁺. These inputs are unchecked:
- their local colouring facts, proved for ladders of regular uncountable cofinality, in a cofinality-ω version;
- fusion and the step that realises the answers, with supports of size η;
- scheduling without ♦, by blocks of size μ_n cofinal in η;
- their Theorem B itself.

We use the game only to state §8.6 precisely.

### 7.5 Remark: changing κ does not help

This is a reading of [Elc26, §9] for an arbitrary target. Assume their Theorem A, and let κ be any uncountable
cardinal. In M every μ > κ that is a limit, or the successor of a regular cardinal, fails as a witness for κ:
- θ⁺ with θ ≥ κ regular fails through G_θ: a subgraph with χ = κ ≤ θ would be countably chromatic;
- a limit μ fails through a disjoint union of G_θ's with θ ≥ κ regular and cofinal in μ.

The successors η⁺ of all singular η ≥ κ remain, whatever κ is. If κ is a limit, the case μ = κ is also open. Raising
κ never removes a singular successor, so a refutation of #1175 in M at any κ needs killers at singular successors.
κ = ℵ1 is the natural target.

### 7.6 Lemma P″: Prikry forcing with interleaved collapses (from a measurable to ℵ_{ω+1})

**Credit.** Proposed by Google Gemini in answers to our prompts; checked and written up by the coordinator.
- A second Opus 5.5 session had proved the same lemma independently, and it found no error in this write-up.
- Lemma P″ extends Lemma 6.6 from pure Prikry forcing to Prikry forcing with interleaved collapses.
- Unlike Corollary 6.7, it lands on ℵ_{ω+1}.

**Setting.** Fix the following:
- κ, a measurable cardinal with 2^κ = κ⁺;
- U, a normal measure on κ;
- j: V → M ≅ Ult(V, U);
- K ∈ V, a guiding generic: an M-generic filter on Col(κ^{++}, <j(κ))^M. It exists under 2^κ = κ⁺ by the standard
  argument.

ℙ is Prikry forcing with interleaved Lévy collapses guided by K, in the standard presentation ([Gi10], the section
on Prikry forcing with collapses; see also [Cu10]). The collapses are chosen so that, in V[G]:
- ω1 is preserved;
- the Prikry points become κ_i = ℵ_{3i+2} with the ω1 base (κ_i = ℵ_{3i+3} with the ω2 base), and κ_i⁺, κ_i^{++}
  take the indices in between;
- κ becomes ℵ_ω;
- κ⁺ becomes ℵ_{ω+1}.

For example, take Col(ω1, <κ_0) or, better (see the remarks), Col(ω2, <κ_0), and then Col(κ_{i−1}^{++}, <κ_i). We
write the ω1 base below; the lemma holds for either base.

A condition of stem length k is p = ⟨s, l, f, A, F⟩ where:
- s = ⟨κ_0, …, κ_{k−1}⟩ is the stem;
- l ∈ ℂ_{<k} = Col(ω1, <κ_0) × ∏_{1≤i<k} Col(κ_{i−1}^{++}, <κ_i) is the lower part;
- f ∈ Col(κ_{k−1}^{++}, <κ) is the top part;
- A ∈ U, A ⊆ {α < κ : α inaccessible} (allowed, since U is normal; needed for the chain conditions behind the
  indices above), with min A above κ_{k−1} and above the ordinals mentioned in f;
- F is a function on A with F(α) ∈ Col(α^{++}, <κ) and j(F)(κ) ∈ K.

For stem length 0 put κ_{−1}^{++} := ω1 (ω2 with the ω2 base). Then ℂ_{<0} is trivial and the top part lies in
Col(ω1, <κ) (Col(ω2, <κ)).

**Order.** q ≤ p iff:
- stem(q) end-extends stem(p) by points α_k < … < α_{m−1} of A_p;
- the lower part of q extends l_p ⌢ f_p ⌢ F_p(α_k) ⌢ … ⌢ F_p(α_{m−2}) componentwise;
- the top part of q extends F_p(α_{m−1}), or f_p if m = k;
- A_q ⊆ A_p, and F_q(α) ≤ F_p(α) for α ∈ A_q.

Write ℂ_{≤k} = ℂ_{<k} × Col(κ_{k−1}^{++}, <κ_k). Its definition depends on the finite sequence s_{k+1} = ⟨κ_0, …, κ_k⟩.
It is a small forcing (of size < κ). It is ω1-closed, or ω2-closed with the ω2 base.

**Standard facts used.**
- **(P1)** Stems of conditions in G are initial segments of the generic sequence ⟨κ_n⟩.
- **(P2) Amalgamation.** Two conditions with the same stem and compatible lower and top parts are compatible.
  - Take a common extension (l″, f″) of the lower and top parts.
  - Take F″ representing a common extension in K of j(F)(κ) and j(F′)(κ).
  - Take A″ = {α ∈ A ∩ A′ : α is above the ordinals of f″, and F″(α) ≤ F(α), F′(α)}. It lies in U, by Łoś.
- **(P3) Lower parts are generic.** For each k, let G_{≤k} be the set of (l, f) ∈ ℂ_{≤k} such that some q ∈ G with
  stem of length > k has its first k + 1 collapse components extending (l, f). Then G_{≤k} is V-generic for
  ℂ_{≤k}(s_{k+1}), and G_{≤k} ∈ V[G].
  - Proof. Let D ⊆ ℂ_{≤k}(s_{k+1}) be dense, D ∈ V. The set of q with stem longer than k such that either
    stem(q)↾(k+1) ≠ s_{k+1} or the first k + 1 collapse components of q lie in D is dense in ℙ and lies in V,
    because s_{k+1} ∈ V. G meets it, and by (P1) the first alternative fails for q ∈ G. The filter property follows
    from common extensions in G with long stems.
- **(P4) Top parts.** If p ∈ G has stem s_k, then its top part f lies in Col(κ_{k−1}^{++}, <κ_k), and
  (l, f) ∈ G_{≤k}.
  - Reason: some q ∈ G with q ≤ p has a longer stem, so κ_k ∈ A_p, and min A_p lies above the ordinals of f.
  - The level-k component of q extends f.

**Theorem 7.6 (Lemma P″).** In this setting, let H ∈ V be a graph on κ⁺ such that:
- (i) χ(H) = κ⁺ in V;
- (ii) for every k < ω, every increasing s_{k+1} ∈ [κ]^{k+1} and every V-generic G′ for ℂ_{≤k}(s_{k+1}), V[G′]
  satisfies: for every f: V(H) → ω1, the cross-edge graph H_f = {uv ∈ E(H) : f(u) ≠ f(v)} is countably chromatic.

Then V[G] satisfies:
- χ(H) = κ⁺ = ℵ_{ω+1};
- no subgraph of H has chromatic number ℵ1.

*Proof of χ(H) = κ⁺.*
- **ℙ is κ-centred.** For a stem s, lower part l and top part f, let D_{s,l,f} be the set of conditions with exactly
  these parts. It is centred, by (P2) applied to finitely many conditions at once. There are κ such triples, since κ
  is inaccessible and |Col(λ, <κ)| = κ^{<λ} = κ. In particular ℙ is κ⁺-c.c., so κ⁺ stays a regular cardinal.
- **No colouring with κ colours.** Suppose p_0 forces that ċ: V(H) → κ is a proper colouring.
  1. In V, for each vertex u, pick p_u ≤ p_0 and ξ_u < κ with p_u ⊩ ċ(u) = ξ_u.
  2. Let γ_u index the centred class D_{s,l,f} that contains p_u.
  3. Colour u by (γ_u, ξ_u). This uses κ colours.
  4. Suppose an edge uv gets the same colour. Then p_u and p_v lie in one centred class, so they have a common
     extension. That extension forces ċ(u) = ċ(v), which contradicts properness.
  5. So χ(H) ≤ κ in V, which contradicts (i).
- **Conclusion.** So χ(H) = κ⁺ in V[G].
- **A stronger hypothesis.** "No independent set of size κ⁺" also survives, by the same pigeonhole on centred
  classes.

*Proof that no subgraph has χ = ℵ1.* By Fact 3.1(b), it suffices that χ(H_f) ≤ ℵ0 for every f: V(H) → ω1 in V[G].
Here ω1 is the same in V and in V[G]. Fix a name ḟ.
1. **Define f_k.** For each k, define in V[G_{≤k}] the partial function f_k by:
   f_k(u) = ξ iff some condition ⟨s_k, l, f, A, F⟩ ∈ ℙ with (l, f) ∈ G_{≤k} forces ḟ(u) = ξ̌.
   The parameters ℙ, ḟ, K and s_k lie in V, so f_k ∈ V[G_{≤k}].
2. **Single-valued.** The lower and top parts of two witnessing conditions lie in the filter G_{≤k}, so they are
   compatible. By (P2) the two conditions are compatible, so the values agree.
3. **Covering.** For each u, some p ∈ G decides ḟ(u), by genericity. Say p has stem s_k. By (P4) its parts lie in
   G_{≤k}. So u ∈ dom f_k, and f_k(u) = ḟ^G(u).
4. **Colouring.** Extend f_k by 0 to all of V(H). Apply (ii) in V[G_{≤k}], with s_{k+1} the actual generic sequence,
   which is in V. This gives g_k ∈ V[G_{≤k}] ⊆ V[G] that properly colours H_{f_k} with ω colours.
   - In V[G], let k(u) be the least k such that some condition **in G** with stem s_k decides ḟ(u). Such a k
     exists by step 3, and f_{k(u)}(u) = ḟ^G(u) by steps 2 and 3.
   - Set g(u) = (k(u), g_{k(u)}(u)) ∈ ω × ω.
   - **Caution.** Defining k(u) as "the least k with u ∈ dom f_k" would be wrong. A condition with stem s_k and parts
     in G_{≤k} that is not in G may force a value different from the true one, for instance when its measure-one set
     misses κ_k. A version of the argument in the Gemini exchange had this slip; defining k(u) through G repairs it.
5. **g is proper on H_f.** Let uv ∈ E(H) with g(u) = g(v). Then k(u) = k(v) = k and g_k(u) = g_k(v). Since g_k
   properly colours H_{f_k}, uv is not an edge of H_{f_k}, so f_k(u) = f_k(v). Since k = k(u) = k(v), these are the
   true values, so ḟ^G(u) = ḟ^G(v). So g properly colours H_f with countably many colours. ∎

**Corollary 7.7.** Suppose ZFC + "κ is measurable, 2^κ = κ⁺, and some graph H on κ⁺ satisfies (i) and (ii)" is
consistent, for either base. Then so is ZFC + "ℵ_{ω+1} is not a witness for ℵ1".

*Proof.* In V[G], H has χ = ℵ_{ω+1} and no subgraph of chromatic number ℵ1 at all, triangle-free or not. ∎

**Remarks.**
- **Why (ii) concerns ω1-valued maps only.** After the forcing, κ is a singular strong limit. So Theorem 5.2 forces
  subgraphs of H with chromatic numbers cofinal in κ. Hence the analogue of (ii) for θ-valued f must fail for large
  θ < κ, or the same argument would give a contradiction.
- **Choice of base.**
  - With the base Col(ω2, <κ_0), every ℂ_{≤k} is ω2-closed, and κ still becomes ℵ_ω.
  - With an ω1 base, our second session claimed that the hypothesis is degenerate: that (ii) implies that
    Col(ω1, κ⁺) forces χ(H) ≤ ℵ0. **This is an unproved claim.** Our referee could reconstruct only a weaker
    statement, about the initial segments H↾α⁺ for U-almost all α < κ. Corollary 7.7 does not depend on it. We
    prefer the ω2 base only as a precaution.
- **What is left** is the host question (Q5) of §9. The implication is one-way: a host gives "ℵ_{ω+1} is not a
  witness"; we do not claim the converse. Hosts for the singular strong limits of uncountable cofinality
  are (Q7).

## 8. Obstructions to methods

### 8.1 Countable columns below a singular

Let μ be singular with 2^{cf μ} ≤ μ (Theorem 5.3), or measurable (Proposition 6.4 with σ = ℵ0, since μ⁺ ≤ 2^μ). Then
no graph with χ = μ⁺ has a countable column for every map into every ν < μ. So a killer at a singular successor
cannot get its ℵ1-behaviour from columns below μ. It must contain its own killers below μ (Corollary 7.1).

### 8.2 Product-like and densely glued hosts

Proposition 5.4, Lemma 5.5 and Corollaries 5.4.1 and 5.5.1 exclude the following hosts:
- hosts containing a full or half ℵ1-blow-up of a triangle-free, uncountably chromatic graph;
- disjunctive products of gap graphs;
- families of disjoint sets with countably complete ideals that are densely joined along a triangle-free,
  uncountably chromatic pattern.

A working host must be "thin". Heuristically (no definition or proof is given here), a scale host that places a gap
graph at one coordinate per pair is not thin enough in general, since it can contain the half blow-up of Corollary
5.5.1.

### 8.3 Rectangular hosts

**Lemma 8.3 (ZFC).** Let H be a graph with |V(H)| = λ and cf λ > ω. Suppose every two disjoint λ-sized subsets of
V(H) are joined by an edge. Then H has a subgraph of chromatic number exactly ℵ1, namely H_f for a suitable
f: V(H) → ω1. If H is triangle-free, H is therefore not a killer.

*Proof.*
- **The pieces.** λ is uncountable, so V(H) splits into pieces A_ξ (ξ < ω1) of size λ. Put f(x) = ξ for x ∈ A_ξ.
  Then f properly colours the column graph H_f, so χ(H_f) ≤ ℵ1.
- **A large colour class in each piece.** Suppose g: V(H) → ω properly colours H_f. For each ξ, A_ξ is the union
  of the countably many sets g⁻¹(k) ∩ A_ξ. Since cf λ > ω, one of them, for k = k_ξ, has size λ.
- **The edge.** Two indices ξ ≠ ζ have k_ξ = k_ζ = k. The sets g⁻¹(k) ∩ A_ξ and g⁻¹(k) ∩ A_ζ are disjoint and of
  size λ, so some edge xy joins them. Since f(x) = ξ ≠ ζ = f(y), xy lies in H_f, and g(x) = g(y) = k. This
  contradicts properness.
- **Conclusion.** So χ(H_f) = ℵ1. H_f is triangle-free if H is. ∎

This is Lemma 5.5 with pattern K_{ω1} (not triangle-free), with the ideal of sets of size < λ, and with g = f.

**Corollary 8.3.1.** Let G have no subgraph of chromatic number exactly ℵ1, for example a triangle-free killer.
Then every W ⊆ V(G) with cf|W| > ω contains two disjoint |W|-sized sets with no edge between them. In particular,
triangle-free colour classes of rectangular strong colourings are not killers. Here a rectangular strong colouring
is a colouring of [λ]², with cf λ > ω, in which every two disjoint λ-sized sets realise every colour.

**Credit.** Lemma 8.3 was observed in an exchange with Google Gemini, and the proof was checked by the coordinator.
As far as we found, it is not in the literature.

### 8.4 Ground □-graphs

By Corollary 6.3, take Rinot's graph in a □ model and try to make it, or a graph containing it, into a killer by
forcing. That cannot work with a < μ⁺-closed forcing. It also needs a forcing that destroys the guessing (5)_ω,
and then a new proof of the lower bound χ = μ⁺.

### 8.5 Facts about A(μ,ν) (ZFC)

**Lemma 8.5.**
- (a) For infinite ν ≤ μ, χ(A(μ,ν)) ≤ 2^ν. (For finite ν ≥ 1 this fails: the constant functions form a K_ω
  in A(μ,1).)
- (b) For ν < μ ≤ μ′, χ(A(μ′,ν)) ≤ χ(A(μ,ν)). For ν ≤ μ ≤ μ′, χ(A(μ′,ν)) ≤ χ(EH(μ,ω)). Also χ(A(μ,ν)) is
  non-decreasing in ν, since E(A(μ,ν)) ⊆ E(A(μ,ν′)) for ν ≤ ν′.
- (c) Let η be a cardinal and ν < η. Every subgraph of A(η,ν) on fewer than η vertices is countably chromatic. If
  cf η = ω, the same holds for subgraphs on η vertices.
- (d) Let I be a proper ideal on μ, closed under countable unions, that contains every set of size < ν. If
  |P(μ)/I| ≤ κ, then χ(A(μ,ν)) ≤ κ^ℵ0.
- (e) If μ is measurable, χ(A(μ,ν)) = ℵ0 for every infinite ν ≤ μ.
- (f) A(ω1, ω) contains K_{ℵ1}, so χ(A(ω1, ω)) ≥ ℵ1. With (a), χ(A(ω1,ω)) = ℵ1 under CH.

*Proof.*
- **(a)** Fix T ⊆ μ of size ν, and colour f by f↾T, which takes ω^ν = 2^ν values. Two functions with the same
  colour agree on at least ν points, so they are not adjacent.
- **(b)** Restriction to the first μ coordinates is a homomorphism. If f and g agree on fewer than ν points of μ′,
  their restrictions agree on fewer than ν ≤ μ points of μ, so they are distinct and adjacent in A(μ,ν), and in
  EH(μ,ω) = A(μ,μ).
- **(c), fewer than η vertices.** Let X have fewer than η vertices. The agreement sets of the edges inside X are
  fewer than η sets, each of size < ν. So some coordinate ξ < η lies in none of them. Then f ↦ f(ξ) is a proper
  ω-colouring of A(η,ν)[X].
- **(c), η vertices with cf η = ω.** Write X = ⋃_n X_n, increasing, with |X_n| < η. Colour f ∈ X by the least n
  with f ∈ X_n, together with its colour in a proper colouring of X_n.
- **(d)** Colour f by the sequence ⟨[f⁻¹(n)]_I : n < ω⟩. If f and g get the same colour, the set where they
  differ lies in ⋃_n (f⁻¹(n) ∖ g⁻¹(n)) ∈ I. So their agreement set is I-positive and has size ≥ ν.
- **(e)** Let U be a μ-complete nonprincipal ultrafilter on μ. (Applying (d) to its dual ideal gives only 2^ℵ0.)
  Colour f by the n with f⁻¹(n) ∈ U. Two functions with the same colour agree on a set in U, of size μ ≥ ν, so they
  are not adjacent. Constant functions form an infinite clique, so χ = ℵ0.
- **(f)** Fix injections e_ξ: ξ → ω for ξ < ω1. For α < ξ, put f_α(ξ) = e_ξ(α) + 1. Below and at α, define
  f_α↾(α+1) = h_α by recursion on α:
  - Each earlier f_β (β < α) gives a function g_β on α + 1. It equals h_β on β + 1, and is ξ ↦ e_ξ(β) + 1 on
    (β, α].
  - These are countably many functions on a countable set. Choose h_α by finite avoidance so that it agrees with
    each of them at only finitely many points: enumerate both, and at the k-th point avoid the first k values.
  - Then f_β and f_α (β < α) agree only at finitely many ξ ≤ α, and nowhere above α, where e_ξ is injective. ∎

If 2^η = η⁺ and cf η = ω, then by (c), χ(A(η,ν)) > ℵ0 is an incompactness phenomenon at η⁺. Compactness at η⁺ for
countable chromatic number would make it ℵ0.

### 8.6 Theorem (the label layer; ZFC)

Let η be a singular strong limit with cf η = ω. Assume:

**(K′)** there is κ < η such that, for cofinally many ν < η, some μ with ν < μ ≤ η has χ(A(μ,ν)) ≤ κ.

(With μ = η, this is question **(K)**: sup_{ν<η} χ(A(η,ν)) < η.)

**Equivalences.** (K′) is equivalent to (K), by Lemma 8.5(b) and the monotonicity in ν. And (K) is equivalent to
χ(N_η) < η: (K) ⇒ χ(N_η) < η is Step 2 below, and A(η,ν) ⊆ N_η gives the converse. So the theorem reads
"χ(N_η) < η ⇒ Opponent wins with labels".

Then:
- (a) Opponent has a winning strategy in 𝔊_η that uses labels only. The replies are arbitrary.
- (b) No family of rows satisfies (M_η).

*Proof.*
- **Step 1.** By Lemma 8.5(b), χ(A(η,ν)) ≤ κ for cofinally many ν < η.
- **Step 2: χ(N_η) ≤ κ^ℵ0 < η.**
  - Split η into pieces P_n (n < ω) of size η. Choose ν_n increasing and cofinal in η from Step 1, and proper
    colourings d_n of A(P_n, ν_n) ≅ A(η, ν_n) into κ.
  - Colour f: η → ω by ⟨d_n(f↾P_n)⟩_n. If f and g get the same colour, then for each n, f↾P_n and g↾P_n agree on at
    least ν_n points. So f and g agree on η points, and they are not adjacent in N_η.
  - κ^ℵ0 ≤ 2^κ < η, since η is a strong limit.
- **Step 3: the labels.** Fix a proper colouring c of N_η into κ^ℵ0 < η colours. Give row 0 its own label, and
  give row a ≥ 1 the label k_a = 1 + c(z_a↾D_1), identifying D_1 with η.
  - Let 1 ≤ b < a have k_b = k_a. Then z_b↾D_1 and z_a↾D_1 are not N_η-adjacent, so they agree on η coordinates
    of D_1 ⊆ D_b. Hence |J_ba| = η, and (b, a) is not a match.
  - Row 0 has a unique label, so it is never matched.
- The same assignment, with any replies, refutes (M_η). ∎

**Meaning.** In a model where (K′) holds at η, the matrix property (M_η), as formalised in §7.4, fails at η⁺. That
(M_η) is the lower-bound mechanism of [Elc26] is our reading (§7.4). That
mechanism is a matched pair of countable-valued rows with small agreement, equal labels, and equal replies on the
agreement set. The failure holds for every choice of rows, generic or adaptive, even with replies restricted to
ω1. A killer of η⁺ there would need a different lower-bound idea. This complements [Elc26, §10], where replies
range over η and (M) fails at every singular strong limit, in ZFC.

### 8.7 Measurable widths

**Proposition 8.7 (ZFC + θ measurable).** For every family of rows z_a: a × θ → ω (a < θ⁺), the matrix property (M)
of [Elc26] at width θ fails, for any reply alphabet. The same labels-only argument wins the width-θ game.

*Proof.*
- Fix a θ-complete nonprincipal ultrafilter U on θ. For a ≥ 1, the row z_a(0, ·): θ → ω is constant, with value
  e_a, on a set X_a ∈ U.
- Put k_a = e_a + 1, and k_0 = 0.
- If 1 ≤ b < a and k_b = k_a, then z_a and z_b agree on {0} × (X_a ∩ X_b), a set of size θ. So |J_ba| = θ and
  there is no match. ∎

So the engine of [Elc26] cannot run at a width that is measurable in the model where the matrix is applied, which
is consistent with their ground being L.

- **Scope.** Proposition 8.7 is a statement about row families in the model where the matrix is used. By §7.4 that
  is the ground of the host-building forcing. So it blocks the engine only if θ is measurable in that ground.
  Measurability can be created by later forcing, so this does not exclude a host for Corollary 6.7 or Theorem 7.6
  built over a ground in which κ is not yet measurable. Our second session proved the same for matrix principles of
  this shape: rows on a common block of size κ. That elcontemplador's mechanism has this shape is our reading, a
  sketch.
- **Hosts are ℵ1-incompact.** Let H have no subgraph of chromatic number ℵ1. Then every subgraph of H on at most ℵ1
  vertices is countably chromatic, because its chromatic number is at most ℵ1 and cannot equal ℵ1. So any
  compactness principle saying that uncountable chromatic number reflects to a subgraph of size ℵ1 rules such hosts
  out. Only an exact-ℵ1 version of reflection could help.

**Corollary 8.7.1.** If η is the limit of an ω-sequence of measurable cardinals, then (K′) holds at η with κ = ℵ0
(Lemma 8.5(e)). So Opponent wins 𝔊_η, and (M_η) fails for every row family. Large cardinals below η push the game
to Opponent.

### 8.8 Where (K) holds, and where it is open

**Corollary 8.8.1.**
- (a) In the Eskew–Hayut model of §2, χ(A(ℵ_ω, ν)) ≤ ℵ1 for every ν < ℵ_ω.
- (b) The same holds in the Ben-David–Magidor model (from a supercompact cardinal), granted the property that
  Shelah [Sh:347] states for it and Komjáth's problem list quotes under Problem 41(A) (§2).

In both models, (K′) and (K) hold at η = ℵ_ω with κ = ℵ1. So by Theorem 8.6, Opponent wins 𝔊_{ℵ_ω} with labels
alone, and (M_{ℵ_ω}) fails.

*Proof.*
- **(a)** Given ν < ℵ_ω, choose m with ν < ω_m. By Lemma 8.5(b), χ(A(ℵ_ω, ν)) ≤ χ(EH(ω_m, ω)), which is ℵ1 in
  their model. GCH below ℵ_ω makes ℵ_ω a strong limit, as Theorem 8.6 requires.
- **(b)** By GCH, A(ℵ_ω, ν) has 2^{ℵ_ω} = ℵ_{ω+1} vertices. Since cf ℵ_ω = ω, Lemma 8.5(c) makes its subgraphs on
  at most ℵ_ω vertices countably chromatic. The quoted property with n = 1 then gives χ(A(ℵ_ω, ν)) ≤ ℵ1. ∎

**Proposition 8.8.2 (□_{ω1} + 2^{ℵ1} = ℵ2).** χ(A(ω2, ω)) ≥ ℵ1. Under CH, Lemma 8.5(a) gives the upper bound ℵ1, so
in L, χ(A(ω2, ω)) = ℵ1.

So the countable bound that holds at measurable widths (Lemma 8.5(e)) fails at width ω2 in L. CH is not used for
the lower bound (2^{ℵ1} = ℵ2 is).

**What it does not show.** It gives no information about χ(A(ℵ_ω, ν)), and so none about (K) at ℵ_ω:
- Lemma 8.5(b) gives χ(A(ℵ_ω, ν)) ≤ χ(A(ω2, ν)) for ν < ω2, which goes the wrong way for a lower bound.
- If X maps homomorphically into A(μ, ν) and χ(X) > ℵ0, the image has chromatic number > ℵ0, so by 8.5(c) it has at
  least μ vertices, and at least μ⁺ if cf μ = ω. The ladder graph on ω2 below cannot map into any A(ℵ_ω, ν).
- So it is open, even in L, whether χ(A(ℵ_ω, ν)) = ℵ0 for all ν < ℵ_ω.

*Standard inputs.* We say what we read.
- **(I1)** [Je72] □_{ω1} gives a stationary S ⊆ E^{ω2}_ω that does not reflect: S ∩ α is nonstationary in α for
  every α < ω2 of cofinality ω1.
- **(I2)** [Sh:922] 2^{ℵ1} = ℵ2 gives ♦(S) for every stationary S ⊆ E^{ω2}_ω. We use it in the form for functions:
  there are d_δ: δ → ω (δ ∈ S) such that {δ ∈ S : c↾δ = d_δ} is stationary for every c: ω2 → ω.
- **(I3)** [To07, §7.2] □_{ω1} gives ρ: [ω2]² → ω1 such that, for all α < β < γ < ω2:
  - (a) {α < β : ρ(α,β) ≤ ζ} is countable for every ζ < ω1;
  - (b) ρ(α,γ) ≤ max(ρ(α,β), ρ(β,γ));
  - (c) ρ(α,β) ≤ max(ρ(α,γ), ρ(β,γ)).

  We did not read Todorcevic's book. We read (b) and (c) as stated in [LH15] (citing [To07, Lemma 7.2.2 and Theorem
  7.2.13]), for ρ_κ derived from a □(λ)-sequence with the correction
  Λ_κ(α,β) = max{ξ ∈ C_β ∩ (α+1) : κ divides otp(C_β ∩ ξ)}.
  - A □_{ω1}-sequence ⟨C_β⟩ is a □(ω2)-sequence, since it cannot be threaded, and otp(C_β) ≤ ω1. So
    Λ_{ω1}(α,β) = min C_β, and ρ = ρ_{ω1} satisfies ρ(α,β) ≥ otp(C_β ∩ α) and ρ(α,β) ≥ ρ(α, min(C_β ∖ α)).
  - (a) then follows by induction on β. If ρ(α,β) ≤ ζ, let i = otp(C_β ∩ α) ≤ ζ; then min(C_β ∖ α) = C_β(i), and
    either α = C_β(i) or ρ(α, C_β(i)) ≤ ζ. So {α < β : ρ(α,β) ≤ ζ} ⊆ ⋃_{i≤ζ} {α ≤ C_β(i) : α = C_β(i) or
    ρ(α, C_β(i)) ≤ ζ}, a countable union of countable sets.
  - The bound otp(C_β) ≤ ω1 is essential: (a) fails for ρ_κ from a general □(ω2)-sequence. (Checked by our referee
    against [LH15].)

*Proof.*

**Step 1: a ladder graph H.** For δ ∈ S, choose L_δ ⊆ δ, cofinal of order type ω, that meets d_δ⁻¹(n) for every n
with d_δ⁻¹(n) unbounded in δ. H is the graph on ω2 with the edges {β, δ} for δ ∈ S and β ∈ L_δ.
- **χ(H) ≥ ℵ1.**
  - Let c: ω2 → ω. Let U be the set of n with c⁻¹(n) unbounded in ω2, and let γ0 < ω2 bound the other classes.
  - The δ > γ0 such that c⁻¹(n) ∩ δ is unbounded in δ for every n ∈ U form a club. Pick δ ∈ S in this club with
    c↾δ = d_δ.
  - Then n = c(δ) lies in U, because δ > γ0. So d_δ⁻¹(n) = c⁻¹(n) ∩ δ is unbounded in δ, and L_δ contains some β
    with c(β) = n. So c is not proper.
- **H↾α is countably chromatic for every α < ω2.** By induction on α.
  - If α = α′ + 1, give α′ a new colour.
  - If α is a limit, choose a closed cofinal C ⊆ α with 0 ∈ C and C ∩ S = ∅:
    - an ω-sequence of successor ordinals if cf α = ω;
    - a club in α that misses S, by (I1), if cf α = ω1.
  - Every δ < α lies in a block [γ, γ′), where γ = max(C ∩ (δ + 1)) and γ′ is the next point of C.
  - Each block lies in H↾γ′, which is countably chromatic by induction. Fix such a colouring c_γ of the block.
  - If δ ∈ S lies in the block of γ, then δ > γ, because γ ∉ S. So L_δ ∩ γ is finite.
  - Define m(δ) by recursion as the least m different from m(β) for the finitely many β ∈ L_δ ∩ γ. Colour δ by
    (c_γ(δ), m(δ)).
  - An edge inside a block is separated by c_γ. An edge {β, δ} across blocks has β < γ ≤ δ, so β ∈ L_δ ∩ γ, and it
    is separated by m.
- **A proper colouring q: ω2 → ω1 of H.** By recursion, q(δ) = min(ω1 ∖ q[L_δ]), with L_δ = ∅ for δ ∉ S.

**Step 2: coherent injections.** Fix a bijection π: ω1 × ω1 → ω1. For α < v < ω2, put
e_v(α) = π(ρ(α,v), otp{α′ < α : ρ(α′,v) = ρ(α,v)}). By (a) the order type is countable. The map e_v: v → ω1 is
injective.

*Claim.* For β < δ, the set D(β,δ) = {α < β : e_β(α) ≠ e_δ(α)} is countable.
- If α < β and ρ(α,β) > ρ(β,δ), then ρ(α,β) = ρ(α,δ): (b) gives ρ(α,δ) ≤ ρ(α,β), and (c) gives ρ(α,β) ≤ ρ(α,δ).
- So B = {α < β : ρ(α,β) ≠ ρ(α,δ)} is contained in {α < β : ρ(α,β) ≤ ρ(β,δ)}, which is countable by (a).
- Let N be the countable set of the values ρ(α,β) and ρ(α,δ) for α ∈ B.
- Let α < β with α ∉ B and ξ = ρ(α,β) = ρ(α,δ) ∉ N. For α′ < β, ρ(α′,β) = ξ iff ρ(α′,δ) = ξ: both fail for
  α′ ∈ B, and the two values coincide for α′ ∉ B. So the order types in e_β(α) and e_δ(α) agree, and
  e_β(α) = e_δ(α).
- Hence D(β,δ) ⊆ B ∪ ⋃_{ξ∈N} {α < β : ρ(α,β) = ξ}, a countable set. ∎

**Step 3: virtual rows.** Let O be the set of odd natural numbers, and fix injections e′_ζ: ζ → O for ζ < ω1. By
recursion on δ < ω2, choose a countable ordinal b(δ) and Φ(δ): ω1 → O as follows.
- **The bound.** b(δ) ≥ q(δ). Also b(δ) ≥ b(β), q(β) and e_δ(α) for every β ∈ L_δ and α ∈ D(β,δ). This is a
  countable set of countable ordinals.
- **Above the bound.** Φ(δ)(ζ) = e′_ζ(q(δ)) for b(δ) < ζ < ω1.
- **Below the bound.** On b(δ) + 1, Φ(δ) agrees at only finitely many points with each of the countably many partial
  functions Φ(β)↾(b(δ) + 1) and σ_β, for β ∈ L_δ.
  - Here σ_β is defined on {e_δ(α) : α ∈ D(β,δ)} ⊆ b(δ) + 1 by σ_β(e_δ(α)) = Φ(β)(e_β(α)). It is well defined
    because e_δ is injective.
  - Such a Φ(δ) exists by finite avoidance, as in Lemma 8.5(f).

Then for β ∈ L_δ, Φ(β) and Φ(δ) agree at only finitely many ζ.
- For ζ > b(δ) ≥ b(β): Φ(β)(ζ) = e′_ζ(q(β)) ≠ e′_ζ(q(δ)) = Φ(δ)(ζ). This holds because q(β) ≠ q(δ), both are
  below ζ, and e′_ζ is injective.
- At or below b(δ), the choice of Φ(δ) gives finitely many agreements.

**Step 4: the rows.** For α < ω2, let ψ_α be a proper colouring of H↾α by even numbers ≥ 2 (Step 1). For v < ω2,
define z_v: ω2 → ω by:
- z_v(α) = ψ_α(v) for v < α;
- z_v(v) = 0;
- z_v(α) = Φ(v)(e_v(α)) for α < v.

Let {β, δ} be an edge with β ∈ L_δ. Then z_β and z_δ agree:
- at no α > δ, since ψ_α(β) ≠ ψ_α(δ);
- at no α ∈ [β, δ]. At α = δ the values are ψ_δ(β) ≥ 2 and 0. For β ≤ α < δ, z_δ(α) is odd and z_β(α) is even
  (0 at α = β);
- at finitely many α < β with α ∉ D(β,δ). There e_β(α) = e_δ(α) = ζ, so an agreement means
  Φ(β)(ζ) = Φ(δ)(ζ). That happens for finitely many ζ, and e_δ is injective;
- at finitely many α ∈ D(β,δ). An agreement means σ_β(e_δ(α)) = Φ(δ)(e_δ(α)). That happens at finitely many
  points, and e_δ is injective.

So z_β and z_δ are distinct and agree at finitely many points, so they are adjacent in A(ω2, ω). Hence v ↦ z_v is
a homomorphism H → A(ω2, ω), and χ(A(ω2, ω)) ≥ χ(H) ≥ ℵ1. ∎

**Where the method stops.** The incoherence sets D(β,δ) must be absorbable by finite avoidance. For A(ω3, ω), with
ρ from □_{ω2}, they have size ℵ1, and we do not know how to absorb them.

**Remark 8.8.3 (the EH bound is useless in L).** In L, the bound of Lemma 8.5(b) through EH(ω_m, ω) cannot prove (K).
- Let X be a graph on a regular λ whose initial segments X↾α are countably chromatic. Then X maps into EH(λ, ω) by
  v ↦ ⟨c_α(v)⟩_{α<λ}. Here c_α properly colours X↾α with ω colours, and c_α(v) = 0 for α ≤ v. Two adjacent u < v
  agree only at α ≤ v, which is fewer than λ points. (This is the Erdős–Hajnal universality of EH.)
- Eskew–Hayut quote Shelah's graphs of this kind in L, with χ = λ, at successors λ. With them, χ(EH(ω_m, ω)) ≥ ℵ_m
  in L for m ≥ 2.
- We have not checked Shelah's graphs at the source in this form.

**Summary of the status of (K).**
- **True at limits of ω measurables** (Corollary 8.7.1).
- **True at ℵ_ω in the Eskew–Hayut model**, and in the model reported by Komjáth's list (Corollary 8.8.1).
- **True under a compactness hypothesis.** Suppose 2^η = η⁺, and every graph on η⁺ whose subgraphs on at most η
  vertices are countably chromatic has χ ≤ κ, for a fixed κ < η. Then (K) holds at η with that κ (Lemma 8.5(c)).
- **Open in L and in M.**
  - In L, χ(A(ω2, ω)) = ℵ1 (Proposition 8.8.2), but this says nothing about A(ℵ_ω, ν).
  - The EH bound is useless in L (Remark 8.8.3).
- **Related to Todorcevic's BSL 2011 Problem 8.17.** Eskew–Hayut report that their computation addresses it. This is
  reported only; we have not read the survey.

So in models with measurables below η, in the Eskew–Hayut model, and in the Ben-David–Magidor model (from a
supercompact; [Ko24, Problem 41(A)]), the
matrix method is blocked at a singular successor. Its fate in L-like models, such as M, rests on (K), which is open
in L.

### 8.9 Diamond alone, finite conditions, and flat hosts

- **Diamond alone.** By Lemma 6.8, plain ♦ gives only a non-club version of Sh:347 Thm 4.1, which does not bind
  ladder-type hosts.
- **Finite conditions.** Theorem F and KS88 use finite-support iterations that book all the maps to be columned.
  Booking λ⁺ maps needs length of cofinality λ⁺. Such an iteration adds a Cohen real at each limit stage of
  countable cofinality (a standard fact), so it makes 𝔠 ≥ λ⁺. Engines of this kind therefore produce killers only
  below 𝔠. The successors of singular strong limits lie above 𝔠.
- **Remark (flat hosts are not a shortcut).**
  - Write ℶ_0(λ) = λ and ℶ_{n+1}(λ) = 2^{ℶ_n(λ)}.
  - **The coordinator's bound.** If X is K_r-free (r ≥ 4) and χ(X) > ℶ_{r−3}(λ), then X has a triangle-free
    subgraph with χ > λ. The case r = 4 with λ = ℵ0, where ℶ_1(ℵ0) = 2^ℵ0, is KS88 Thm 4. The rest is by
    induction on r. The induction is not written out here and is not part of our claims.
  - Unconditionally (r = 4, KS88 Thm 4): a graph with χ > 2^ℵ0 whose triangle-free subgraphs are all countably
    chromatic contains K_4.
  - Conditionally on the bound: it contains K_r for every r with χ > ℶ_{r−3}, and at ℶ_ω⁺ every finite K_r.
  - So, granted the bound, the route through flat graphs above 2^ℵ0 is not a shortcut.

## 9. Open questions: what would close #1175 at κ = ℵ1

**(A) Closing it negatively.** This means the consistency of "no witness for ℵ1", and so the failure of `erdos_1175`
in some model. Together with DotCSV it would give independence, relative to large cardinals.
- It needs a model of ZFC in which every successor μ ≥ ℵ1 has a killer. By Beltran, no μ is then a witness.
- In M, the successors of regular cardinals already fail ([Elc26]; our review found no error). So in M, or in any
  model of their Theorem A, exactly this is missing:
  - **(Q1)** For every singular η, a graph H_η with χ(H_η) = η⁺ and no triangle-free subgraph of chromatic number
    exactly ℵ1.
- What this note says about H_η:
  - Under GCH every singular η is a strong limit. So by Corollary 7.1, H_η contains killers of cardinals cofinal
    in η; for η = ℵ_ω, killers of ℵ_n for infinitely many n.
  - By §8, H_η contains no dense gluing along a triangle-free pattern, does not contain blow-ups, is not rectangular on any set of uncountable
    cofinality (if it is triangle-free), and is not Rinot's graph.
  - If (K′) holds at η in the model, the lower bound χ(H_η) = η⁺ cannot come from a small-agreement matrix.
  - Both cofinalities are needed: ℵ_{ω+1} (cf ω) and ℵ_{ω1+1} (cf ω1). Only countable cofinality was studied here.
- Alternatively, in a model of Theorem F (¬CH): killers at every successor μ ≥ 𝔠, including successors of regular
  cardinals, which Theorem F does not reach.

**(B) Closing it positively.** This means a ZFC proof that some μ is a witness for ℵ1.
- μ needs (G1) at μ and (G2) (§7.3).
- If [Elc26] is right, μ is the successor of a singular cardinal in M. In models from Komjáth 2002 [Ko02], Thm 3
  (with Land; also in Theorem F's), μ ≥ 𝔠.

**Narrower questions from this note.**
- **(Q2) (K) in L, or in M** (GCH, □_η, no large cardinals).
  - **Status of (K):** true in the Eskew–Hayut model (Corollary 8.8.1), and open in L. By §8.6 it is the question
    "χ(N_{ℵ_ω}) < ℵ_ω in L?".
  - In L, χ(A(ω2, ω)) = ℵ1 (Proposition 8.8.2), but this gives no information about A(ℵ_ω, ν).
  - χ(A(ω3, ω)) bears only on κ = ℵ0, since χ(A(ω3, ω)) ≤ χ(A(ω2, ω)) ≤ ℵ1 under CH. Whether (K) fails in L turns on
    large ν: whether χ(A(ℵ_ω, ℵ_n)) is unbounded in ℵ_ω.
  - The natural attempt to refute (K) in L is a ρ-construction with ℵ_{ω+1} vertices and ℵ_ω coordinates, from
    □_{ℵ_ω}. There the rows of 8.8.2 have no part "α > v", since there are fewer coordinates than vertices. This is
    the difficulty (our referee's observation).
  - Eskew–Hayut report that Komjáth (1992) showed χ(EH(ω2, ω)) to be independent of ZFC + GCH. We have not read that
    paper.
  - If χ(N_η) < η in the model, Theorem 8.6 makes (M_η) fail.
  - If χ(N_η) ≥ η, the reply layer decides.
- **(Q3) The reply layer (cf η = ω only).** If χ(N_η) ≥ η (equivalently, (K) fails), can Row also beat the replies
  in 𝔊_η? With the unchecked inputs of §7.4, a winning strategy would give a killer of η⁺, for example of ℵ_{ω+1}.
  It would not give (Q1) by itself: 𝔊_η is defined only for cf η = ω, and (Q1) also needs η such as ℵ_{ω1}, which
  would need a cofinality-ω1 game. It is the most direct route we found inside current methods.
- **(Q4) Sequence matching.** Can a lower bound use ω matched steps, one per block of coordinates, instead of one
  matched pair? Bypassing (K′) this way is untested.
- **(Q5) The host question at a measurable.** By Theorem 7.6, "ℵ_{ω+1} is not a witness" would follow from a
  consistent positive answer to this question: at a measurable κ (with 2^κ = κ⁺), is there a graph on κ⁺ with
  χ = κ⁺ (for example, with no independent set of size κ⁺, the stronger hypothesis of §7.6) whose (κ⁺, ℵ1)-gap
  property is indestructible under the small Lévy collapse products ℂ_{≤k}?
  - We take these products with the ω2 base, which makes them ω2-closed. Our second session claimed, without a
    proof we can include, that the hypothesis is degenerate with an ω1 base (§7.6).
  - The gap property means that every f: V → ω1 has a countably chromatic cross-edge graph.
  - This is open as far as we found.
  - Proposition 8.7 shows that the engine of [Elc26] cannot build such a host when run in a model where κ is
    measurable.
  - The weaker (Q_meas) of Corollary 6.7 drops indestructibility. It would give one failing successor of a singular
    strong limit, though not necessarily ℵ_{ω+1}.
- **(Q6)** In M, is ℵ_{ω+1} a witness? A positive answer contains (G1) at ℵ_{ω+1}.
- **(Q7) All singular cardinals at once.** Theorem 7.6 handles one singular successor. A full independence result
  at κ = ℵ1 needs, in one model, a killer at η⁺ for every singular η (under GCH, every singular strong limit), while
  the regular successors keep failing.
  - The singular strong limits of uncountable cofinality, such as ℶ_{ω1}, are open.
  - Prikry forcing does not apply there. In Magidor's forcing for cofinality ω1 and in Radin forcing, conditions have
    finite lower parts. But the generic club has order type ω1, so the stems of conditions in G range over ℵ1 finite
    sets, and indexing by stems, as in 6.6 and 7.6, would use ℵ1·ℵ0 colours instead of ℵ0.
- **(Q8) The other successors in the same model.** A negative answer through Theorem 7.6 also needs, in the same
  V[G], killers at every new ℵ_n (n ≥ 2) below ℵ_ω and at every successor above ℵ_{ω+1}. They must be created
  inside, or survive, the collapses ℂ_{≤k} and ℙ. We have not studied this.

## 10. Novelty (as far as we found)

**Sources read.**
- Sh:347, OCR of the scan; the right margins of the odd pages are cut.
- Komjáth's 2011 survey; his "Subgraph chromatic number" (2002, author's file); his Erdős–Hajnal problem list
  (author's preprint of 18 Sep 2024).
- Rinot 2015 (2013 preprint); Lambie-Hanson–Rinot, arXiv:1708.06929; Jirattikansakul–Oren–Rinot,
  arXiv:2412.13584; Erdős–Hajnal 1968.
- Eskew–Hayut, arXiv:2410.14359 (TeX source); Lambie-Hanson, arXiv:1510.04067; arXiv:2509.16755 (Cummings).
- Lopez's paper (v2.2, LaTeX source) and its README; the statements in Yu's Zenodo notes.
- The EPAD pages for #739 and #1175, and submissions rrzjvv, 7mjpvq and eeam0i.
- elcontemplador's numbered Markdown files at 79693fd.
- A few web searches.

**Per result.**
- **Theorem 5.2, Lemma 5.1:** not ours (Yu; Lopez; DotCSV's product step; Komjáth 2002).
- **Theorem 5.3:** the column form of the same argument, under 2^{cf μ} ≤ μ. New as an explicit statement as far as
  found, but immediate from Yu/Lopez.
- **Proposition 5.4, Lemma 5.5 and corollaries:** standard blow-up and density arguments, with high folklore-risk.
  Lemma 5.5 is the ℵ1 form of our Lemma B (mqun6j).
- **Lemma 5.6:** standard.
- **Propositions 6.1–6.2:** the closest known results are [Ri15, Thm 3.3] (under the same hypotheses, graphs of size
  λ⁺ for every target chromatic number up to λ, with small subgraphs countably chromatic) and Rinot's graphs reported
  in [Ko24] (from □_λ + 2^λ = λ⁺, for each ω < κ ≤ λ⁺ a graph on λ⁺ with Col = Chr = κ whose subgraphs of size ≤ λ
  are countably chromatic). Those are separate graphs, not subgraphs of R. That R itself has subgraphs of every
  chromatic number κ ≤ μ is new as far as found. The proof is his Claim 3.1.1 with one extra index.
- **Proposition 6.4:** not found in any checked source, and routine for an expert (our referee): the technique of
  Lopez's Proposition 2 with an ultrafilter limit. Corollary 6.5 is our referee's.
- **Lemma 6.6:** a standard Prikry-forcing argument. New as a statement as far as found.
- **Theorem 7.6 (Lemma P″):** a standard argument with Prikry forcing and collapses, in Gitik's presentation. It was
  proposed by Google Gemini and checked by the coordinator. New as a statement as far as found.
- **Lemma 6.8:** not new. It is Shelah's proof of [Sh:347, Thm 4.1] with ♦(S) on a stationary set (§6.8).
- **Corollaries 7.1–7.2:** immediate consequences of Yu/Lopez and of 5.3. As far as we found, they are not stated
  for #1175. [Elc26, §10] states only the failure of their matrix property.
- **Lemma 8.3:** observed with Google Gemini. As far as we found, it is not in the literature, but it is a short
  density argument (a case of Lemma 5.5), so folklore-risk is high.
- **The game 𝔊_η, Lemma 8.5, Theorem 8.6, Propositions 8.7 and 8.8.2, Corollaries 8.7.1 and 8.8.1:** new as far as found.
  - We found no treatment of A(μ,ν) with ν < μ under any name.
  - The graphs A(μ,ν) are subgraphs of the Erdős–Hajnal graphs EH(μ,ω), whose chromatic numbers Eskew–Hayut
    compute in their model. Corollary 8.8.1 rests on their theorem and on [Ko24].
  - Proposition 8.8.2 uses standard tools: walks on ordinals, and ♦ ladder graphs.
  - A lead we did not check: Hajnal–Juhász–Soukup–Szentmiklóssy and Kojman on essentially disjoint families
    (arXiv:1207.1971) describe cliques of such graphs, not independent sets.
- **Not read by us:**
  - Todorcevic's BSL 2011 survey. Eskew–Hayut say their computation addresses its Problem 8.17. We know nothing
    more about that problem and claim nothing about its status.
  - Komjáth's 1992 Bolyai paper on χ(EH(ω2, ω)).
  - Todorcevic's book [To07]. We took the ρ-function from [LH15] and [Cu25].
  - Shelah's L-graphs in the form used in Remark 8.8.3. We took them from Eskew–Hayut's quotation.

That is a search, not a proof of priority.

## 11. INDEPENDENT REVIEW

Two blind referees (Claude Opus 5.5 agents, each given only the repository text and the sources) checked this
package in two halves. Their reports are in our working files; the verdicts were:
- **§§1–6 and 10–13:** 28 items, 20 HOLDS, 8 FIXABLE, 0 FAILS. All 18 labelled results of §§3, 5 and 6 are
  mathematically correct. The fixes were about attribution and wording: Lemma 6.8 is Shelah's proof (now credited
  to him and removed from "ours"); the opening claim is restricted to singular strong limits; DotCSV's result for
  every μ ≥ ℵ2 is marked as resting on the part the site left unchecked; triangle-free qualifiers were added; the
  [Ko24, Problem 41(A)] model is identified as Ben-David–Magidor (from a supercompact); the source of the problem
  statement is the 1999 Budapest booklet, not a single author.
- **§§7–9:** 34 items, 26 HOLDS, 8 FIXABLE, 0 FAILS. Theorem 7.6 and Corollary 7.7, Lemma 8.3, Theorem 8.6,
  Proposition 8.7 and Corollaries 8.7.1, 8.8.1 and Proposition 8.8.2 are correct. The fixes: the host statement
  implies the failure of ℵ_{ω+1}, not conversely; the "degenerate ω1 base" remark is now marked unproved; the order
  on ℙ, stems of length 0 and the proof of (P3) are written out; Lemma 8.5(a) needs ν infinite; Proposition 8.8.2
  says nothing about A(ℵ_ω, ν), and the sentences that read more into it were removed; Proposition 8.7 blocks the
  engine only where κ is measurable in the model where the matrix is used; (Q3) is restricted to cofinality ω; the
  Magidor/Radin remark in (Q7) is corrected; the flat-host conclusions are marked conditional; results were
  renumbered (8.8–8.11 became 8.7.1 and 8.8.1–8.8.3).

All required changes were applied. These are AI reviews; **no human has checked this package.**

## 12. WHAT IS MINE (authorship and AI disclosure)

All results labelled here as ours were found by Claude agents working for Nacho Mascort in Claude Code: Claude
Fable 5.2 and Claude Opus 5.5 (Anthropic). **No human has checked them.**

**Ours (new as far as we found):**
- Theorem 5.3. It was found by the coordinating Opus 5.5 session, as a check on a Fable claim that was later
  withdrawn.
- Corollaries 7.1–7.2 as consequences for #1175 (Opus 5.5 and Fable 5.2).
- Proposition 5.4 and Corollary 5.4.1 (Fable 5.2); Lemma 5.5 (Opus 5.5); Corollary 5.5.1 (Fable 5.2).
- Propositions 6.1–6.2 and Corollary 6.3 (Opus 5.5).
- Lemma 6.6 and Corollary 6.7 (Opus 5.5). The proof is Fable 5.2's argument for the withdrawn claim, restricted to
  maps into ω1.
- Proposition 6.4 (Fable 5.2). The proof given is the blind referee's (Opus 5.5), and so is Corollary 6.5.
- The game 𝔊_η, Lemma 8.5, Theorem 8.6, Corollary 8.7.1 and Remark 7.5 (Fable 5.2).
- Proposition 8.7 (Opus 5.5).
- Corollary 8.8.1, Proposition 8.8.2 and Remark 8.8.3: by a Claude agent session working on the graphs A(μ,ν).
  - Corollary 8.8.1 is deduced from Eskew–Hayut's theorem and from [Ko24].
  - Proposition 8.8.2 was checked step by step by the blind referee of this package (§11).
- The bound in the KS88 remark of §8.9 is the coordinator's (Opus 5.5).

**From outside exchanges:**
- Lemma 8.3 was observed in an exchange with Google Gemini; the coordinator (Opus 5.5) checked its proof.
- Theorem 7.6 (Lemma P″) and Corollary 7.7 were proposed by Google Gemini in answers to our prompts. They were checked
  and written up by the coordinator, who also repaired the definition of k(u).

**Not ours:**
- Theorem 5.2 and Lemma 5.1 (Yi Yu; Javi Lopez; DotCSV's §7 product step; Komjáth 2002).
- Rinot's graph and its properties (Rinot; Lambie-Hanson–Rinot; D. Soukup for triangle-freeness).
- Model M and the matrix method (elcontemplador; the WA draft in Ruth Wang's project).
- The positive consistency results (DotCSV).
- The chromatic numbers of EH graphs in the dense-ideals model (Eskew–Hayut).
- The ground results at ℵ1 and ℵ2 (Land; Beltran; Komjáth; Seijo; Wang).
- Sh:347 (including the proof reused in Lemma 6.8), Sh:922, and KS88 with its Thm 4.
- The Lopez Proposition 2 technique behind Proposition 6.4.
- Prikry forcing with collapses (Gitik; Cummings); Todorcevic's ρ-functions; the Ben-David–Magidor model and
  Shelah's remark on it [Sh:347, §5], quoted in Komjáth's problem list.

**Writing.** Nacho Mascort directed the work. This text was written by Claude Opus 5.5 from the working notes and
the referee reports.

## 13. How to check, and scope

**Checks before this package.**
- **Theorem 5.2:** our literature-check session re-derived Lopez's proof line by line.
- **Theorem 5.3:** checked by the coordinator and again by the singular-case session.
- **Proposition 6.4 and Corollary 6.5:** a blind referee rated them HOLDS. The proof here is the referee's, so the
  cosmetic fixes it asked for in the original no longer apply.
- **Lemma 8.3:** checked by the coordinator. The induction behind the remark in §8.9 was checked by the coordinator
  and is not part of the claims.
- **Theorem 7.6:** checked step by step by the coordinator. A second session proved it independently.
- **Eskew–Hayut:** the statements, and the colouring argument of their graph theorem, were checked in the TeX source.
  The proofs of their Main Theorem and of up_sizes were not checked.
- **This package** was then refereed blind, in two halves (§11).
- **[Elc26] and rrzjvv** were refereed blind by us (no error found, and HOLDS, respectively).

**What to check.**
- **5.1–5.3:** the disjointness in 5.1, the König coding, and the count 2^{cf μ} ≤ μ.
- **5.5:** the choice of n_v by countable completeness.
- **6.1:** the role of ξ*, which forces a second large index, and the edge computation min(C_α) > sup(C_δ ∩ α).
- **6.2:** the same edge computation at position n + 1.
- **6.6:** density of the sets A ⊆ A^v_s, and the decision of ġ(v) by one measure-one set.
- **6.8:** the choice of τ″ ∈ B(τ).
- **8.3:** a λ-sized colour class in each piece, which uses cf λ > ω.
- **8.5(f):** the finite-avoidance recursion.
- **7.6:** that k(u) is defined through conditions in G, not through dom f_k; and the facts (P2)–(P4).
- **8.6:** that equal labels force agreement of size η on D_1 ⊆ D_b.
- **8.8.2:** the claim on D(β,δ), and the count of agreements in Step 4. Also the input (I3)(a) for ω1.
- **Small cases:**
  - μ = ℵ_ω in 7.1(c);
  - κ = ℵ0 in 6.1, where the subgraph is countably chromatic, as it must be;
  - θ = ω1 in 8.7, which is not measurable, so 8.7 says nothing there;
  - λ = ℵ_ω in 8.3, where cf λ = ω and the lemma does not apply.

**Scope.**
- **Proved in ZFC:** 5.1–5.6, 7.1–7.2, 8.3, 8.5, 8.6 and the game facts.
- **Under hypotheses:**
  - 6.1–6.3: □_μ + 2^μ = μ⁺; 6.3(d) also uses what [Elc26] states about M;
  - 6.4–6.5 and 8.7: a measurable;
  - 6.6–6.7: a measurable, with the hypothesis (Q_meas) for 6.7;
  - 6.8: ♦(S);
  - 7.6–7.7: a measurable κ with 2^κ = κ⁺, and the hypotheses (i)–(ii) on the host;
  - 8.7.1: measurables below η;
  - 8.8.1: (a) the Eskew–Hayut model; (b) the Ben-David–Magidor model, which needs a supercompact cardinal, and the
    property Shelah states for it, as quoted in [Ko24];
  - 8.8.2: □_{ω1} + 2^{ℵ1} = ℵ2.
- **Sketch only, not claimed:** the reduction of §7.4.
- **Not claimed:** the KS88 bound in §8.9.
- **Left out:** Shelah's Thm 4.1 in L[A] (we have only a sketch), and everything that depends on it.
- No Lean formalisation. No human check. **Nothing here settles #1175.**

## References

- [Cu10] J. Cummings, Iterated forcing and elementary embeddings, in: Handbook of Set Theory, Springer, 2010.
- [Cu25] J. Cummings, arXiv:2509.16755 (read only for the fibre bound of the ρ-function).
- [EH85] P. Erdős, A. Hajnal, Chromatic number of finite and infinite graphs and hypergraphs, Discrete Math. 53
  (1985), 281–285.
- [Elc26] elcontemplador (with OpenAI Codex), Chromatic gaps with a fixed countable bound, research draft,
  31 Dec 2026, github.com/elcontemplador/erdos-1175-chromatic-gaps, commit 79693fd.
- [ER60] P. Erdős, R. Rado, A construction of graphs without triangles having pre-assigned order and chromatic
  number, J. London Math. Soc. 35 (1960), 445–448.
- [EsHa24] M. Eskew, Y. Hayut, Dense ideals, arXiv:2410.14359 (v1, 2024), subsection "Graph colorings".
- [Gi10] M. Gitik, Prikry-type forcings, in: Handbook of Set Theory, Springer, 2010.
- [Je72] R. B. Jensen, The fine structure of the constructible hierarchy, Ann. Math. Logic 4 (1972), 229–308.
- [Ko88] P. Komjáth, Consistency results on infinite graphs, Israel J. Math. 61 (1988), 285–294 (known to us
  through secondary sources).
- [Ko02] P. Komjáth, Subgraph chromatic number, in: S. Thomas (ed.), Set theory: the Hajnal conference, DIMACS Ser.
  Discrete Math. Theoret. Comput. Sci. 58, Amer. Math. Soc., 2002, 99–106.
- [Ko11] P. Komjáth, The chromatic number of infinite graphs — A survey, Discrete Math. 311 (2011), 1448–1450.
- [Ko24] P. Komjáth, The Erdős–Hajnal problem list, Bull. Symb. Logic (2025). We read the author's preprint of
  September 2024 (kope.web.elte.hu/html/p78.pdf); the problem numbers are those of the preprint.
- [KS88] P. Komjáth, S. Shelah, Forcing constructions for uncountably chromatic graphs, J. Symbolic Logic 53 (1988),
  696–707 [Sh:303].
- [LH15] C. Lambie-Hanson, arXiv:1510.04067 (read only for the properties of Todorcevic's ρ-function).
- [LHR17] C. Lambie-Hanson, A. Rinot, Reflection on the coloring and chromatic numbers, arXiv:1708.06929.
- [Lop26] J. Lopez (with OpenAI Codex), Chromatic interpolation for infinite graphs, v2.2, 28 Dec 2026,
  github.com/Javilop/erdos-739-chromatic-interpolation; EPAD submission 96a4h8 (#739).
- [Pr70] K. Prikry, Changing measurable into accessible cardinals, Dissertationes Math. 68 (1970).
- [Ri15] A. Rinot, Chromatic numbers of graphs — large gaps, Combinatorica 35 (2015); we read the 2013 preprint.
- [Sh:347] S. Shelah, Incompactness for chromatic numbers of graphs, in: A Tribute to Paul Erdős, Cambridge Univ.
  Press, 1990, 361–371.
- [Sh:922] S. Shelah, Diamonds, Proc. Amer. Math. Soc. 138 (2010), 2151–2161.
- [To07] S. Todorcevic, Walks on ordinals and their characteristics, Progress in Math. 263, Birkhäuser, 2007 (not
  read by us).
- [Bu99] Some of Paul's favorite problems, booklet circulated at the conference "Paul Erdős and his mathematics",
  Budapest, July 1999 (collected by B. Bollobás, Z. Füredi, A. Hajnal et al.), item 7.92.
- [BDM86] S. Ben-David and M. Magidor, The weak □* is really weaker than the full □, J. Symbolic Logic 51 (1986),
  1029–1033 (reference [16] of [Ko24]).
- Yi Yu, Zenodo 10.5281/zenodo.24733752 (1 Dec 2026) and 10.5281/zenodo.24803117 (3 Dec 2026).
- DotCSV, erdosproblemaday.com submission rrzjvv (18 Dec 2026), §7.
- J. Land (for #740); J. Beltran, EPAD 7mjpvq; D. Seijo, EPAD eeam0i; R. Wang, Hatsuyuki-Ruth/relative-consistency,
  commit c13de41 (erdos-739-gch).
- Our earlier work: EPAD uepndq (DOI 10.5281/zenodo.25843110; github.com/NachoSEO/erdos-1175-shift-graphs); EPAD
  mqun6j and 33786h (github.com/NachoSEO/erdos-results, folder p1175c).
- Formal Conjectures: `FormalConjectures/ErdosProblems/1175.lean`.

## License

- **Text** (this README): MIT License, Copyright (c) 2026 Nacho Mascort. See [`LICENSE`](LICENSE).
- **Code:** there is no code in this package.
- **Formal Conjectures excerpt** (the quoted `erdos_1175` statement): Copyright 2026 The Formal Conjectures Authors,
  Apache License 2.0.
