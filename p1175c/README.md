# Erdős Problem #1175, partial results (follow-up to uepndq): triangle-free subgraphs of Sierpiński graphs (ZFC), and consistently no witness for ℵ1 below a large continuum

**Update (1 Jan 2027):** the consistency result in the title is not new. Most of Theorem F's consequences for #1175 already follow from Komjáth 2002 [Ko02]; see the **Update** after the Results list.

**Claim: partial. This does NOT settle #1175.**

This note is a follow-up to our submission uepndq on shift graphs (31 Dec 2026; DOI
[10.5281/zenodo.25843110](https://doi.org/10.5281/zenodo.25843110); repository
[github.com/NachoSEO/erdos-1175-shift-graphs](https://github.com/NachoSEO/erdos-1175-shift-graphs)).
It answers question (c) of Juan Beltran's submission
[7mjpvq](https://erdosproblemaday.com/submission/7mjpvq). The answer is **no, in ZFC** (§4.2).

**Results.**
- **Lemma B (ZFC; a tool).** A blow-up lemma. Take κ disjoint "columns" carrying κ-complete ideals,
  densely joined along a κ-chromatic pattern graph. The edges between the columns then form a
  subgraph of chromatic number exactly κ. It is triangle-free when the pattern graph is.
- **Corollary B2 (ZFC; an easy consequence, high folklore-risk).** Let S(w,r) be a Sierpiński graph
  in the sense of Erdős–Hajnal 1978, and κ regular uncountable. Suppose some set Y has w-order type κ
  and no r-decreasing κ-sequence. Then S(w,r)[Y] has a triangle-free subgraph of chromatic number
  exactly κ.
  - For ℵ1 and the reals, the key density step is half of a fact that Erdős–Hajnal 1978 call well
    known.
  - For general κ it is half of their Prop. 2.3, which they prove under a stronger hypothesis.
  - They prove a partition relation; the triangle-free conclusion is not in their paper.
- **Answer to Beltran's question (c).** In ZFC, Sierpiński's graph on the reals has triangle-free
  subgraphs of chromatic number exactly κ for every uncountable κ ≤ 2^ℵ0. So its triangle-free
  subgraphs are not all countably chromatic, under ¬CH or under CH.
- **Theorem W (ZFC).** Let κ be an uncountable successor cardinal. Take a Sierpiński graph whose
  well-order has type κ and whose chromatic number is κ. Then it has a triangle-free subgraph of
  chromatic number exactly κ.
- **Theorem F (consistency, ¬CH).** This extends Komjáth–Shelah 1988, Theorem 1, from ω1 to every
  uncountable λ; the case λ = ℵ1 is known.
  - If 2^λ = λ⁺, a ccc forcing gives 2^ℵ0 = λ⁺ and a graph X on λ. X has no uncountable
    independent set, and all its triangle-free subgraphs are countably chromatic.
  - Consequence (F3): no ZFC bound for the "≥" form of the problem can be provably below 2^ℵ0. This is
    its new consequence for #1175, as far as we found.
  - Consequence: consistently, 2^ℵ0 is as large as we like and no uncountable μ < 2^ℵ0 is a witness for
    κ = ℵ1. So ZFC does not prove that ℵ3, ℵ_{ω+1}, ℵ_{ω1+1}, … is a witness. **This is not new.** It
    already follows from Komjáth 2002, Thm 3 [Ko02], with hosts that have no ℵ1-chromatic subgraph at
    all (see the Update below).
  - A concurrent, unrefereed GCH construction (elcontemplador, §2) claims more on the threshold side.

**Update (1 Jan 2027): Komjáth 2002 already gives most of Theorem F's consequences for #1175.** After
publishing we read P. Komjáth, "Subgraph chromatic number", DIMACS Ser. Discrete Math. Theoret. Comput.
Sci. 58 (2002), 99–106 [Ko02], in an author preprint (we assume its theorem numbering is that of the
published version).
- **Its Theorem 3.** If A is a closed set of uncountable cardinals and every singular member of A is a
  limit of A, then a ccc forcing adds a graph X whose induced subgraphs have exactly the uncountable
  chromatic numbers in A. The proof notes that the same holds for all subgraphs. X is a disjoint union
  of graphs on the regular κ ∈ A, and every subgraph of the one on κ has chromatic number ≤ ℵ0 or
  exactly κ.
- **Corollary F2 is not new.** With A = {μ}, for μ regular ≥ ℵ2 (for example ℵ3, ℵ_{ω+1}, ℵ_{ω1+1}),
  there is consistently a μ-chromatic graph with no ℵ1-chromatic subgraph at all.
- **The #1175 parts of F1 and F4 are not new either.** Take A = the cardinals in [ℵ2, λ], and an
  iteration of length λ⁺ over 2^λ = λ⁺. This gives 2^ℵ0 = λ⁺, and every μ in [ℵ2, λ] fails in the
  same way. The paper says only "sufficiently large length", so λ⁺ is our reading, using the same count
  as (R3). With Land for μ = ℵ1, no uncountable μ < 2^ℵ0 is a witness for ℵ1. Komjáth's hosts are
  stronger than ours: they have no ℵ1-chromatic subgraph at all.
- **Under GCH** Komjáth's theorem says nothing, since its models have 2^ℵ0 > max A. In particular,
  successors of singular cardinals such as ℵ_{ω+1} remain open under GCH.
- **What remains of Theorem F:**
  - the graph itself for λ > ℵ1 (no uncountable independent set, every triangle-free subgraph countably
    chromatic);
  - Corollary F3 on the "≥" problem. Komjáth's proof does not control triangle-free subgraphs, so it
    says nothing there.
- The survey [Ko11, §2] cites [Ko02]; we read the survey but missed this. The sections below have been
  corrected to credit [Ko02].

The picture at κ = ℵ1 remains open: **the window at κ = ℵ1 is not tight** (§5).

## 1. Statement worked on

Formal Conjectures, `FormalConjectures/ErdosProblems/1175.lean`, main statement. It was tagged
`research open` on 31 Dec 2026.

```lean
theorem erdos_1175 :
    ∀ (κ : Cardinal), ℵ₀ < κ →
      ∃ (μ : Cardinal),
        ∀ (V : Type*) (G : SimpleGraph V), G.chromaticCardinal = μ →
          ∃ (H : G.Subgraph), H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ
```

In words (a question of Erdős and Hajnal, [Va99, 7.92]): let κ be an uncountable cardinal. Must there
be a cardinal λ (μ in the Lean) such that every graph of chromatic number exactly λ has a triangle-free
subgraph of chromatic number exactly κ? Subgraphs need not be induced.

- We call such a λ a **witness** for κ.
- The variant `threshold_formulation` asks the same for every graph with χ ≥ λ. It is a strengthening.
- The variant `aleph_one` (κ = λ = ℵ1) fails in ZFC by Land's construction (§2).

We write 𝔠 = 2^ℵ0.

## 2. Prior work

**Our earlier submission uepndq** (31 Dec 2026; DOI 10.5281/zenodo.25843110; repository
github.com/NachoSEO/erdos-1175-shift-graphs). All of it is in ZFC.
- Theorem S / S⁺: for regular uncountable κ and μ ≥ (κ^{<κ})⁺, the shift graph Sh_2(μ) has a
  triangle-free subgraph of chromatic number exactly κ.
- Corollary′: for every uncountable κ, Sh_2(μ) has such a subgraph iff χ(Sh_2(μ)) ≥ κ. So shift
  graphs are never counterexamples.
- Theorem S is formalized in Lean 4.

**Concurrent work: elcontemplador**,
[github.com/elcontemplador/erdos-1175-chromatic-gaps](https://github.com/elcontemplador/erdos-1175-chromatic-gaps).
- **Status.**
  - Posted 31 Dec 2026, 15:57 UTC, and written with OpenAI Codex (GPT-6). Codex agents reviewed it,
    and its README says "There has been no human expert validation".
  - It was not on erdosproblemaday.com when we wrote this.
  - **We read only its README and have not checked it.**
- **Claim.** Assuming Con(ZFC), there is one model of ZFC + GCH such that, for every uncountable regular
  θ, some triangle-free G_θ has |G_θ| = χ(G_θ) = θ⁺. Every subgraph Y of G_θ has χ(Y) ≤ ℵ0 or
  χ(Y) = θ⁺. The construction builds on Wang's forcing (below).
- **Consequences it states.**
  - The threshold version fails for every uncountable target.
  - For an uncountable successor κ, a witness must be the successor of a singular cardinal, strictly
    above κ. For κ = ℵ1 the first possibility is ℵ_{ω+1}.
- Its Lean checks cover local lemmas only, not the forcing proof.

**Komjáth–Shelah [KS88]** (Sh:303), FC's reference:
- **Thm 1.** It is consistent that 2^ℵ0 = ℵ2 and there is a graph X on ω1 with Chr(X) = ℵ1 in which
  every subgraph containing no K(ω+1) is countably chromatic.
  - The proof starts from CH and uses a finite-support iteration of length ω2: first a Cohen graph by
    finite conditions, then finite partial ω-colourings.
  - The independent sets of X are controlled through "no stationary independent set".
- **Thm 2.** Consistently with CH, there is a graph on ω1 of chromatic number ℵ1 whose
  triangle-free subgraphs are all countably chromatic.
- **Thm 3.** The same with a K(4)-free host, with 2^ℵ0 = ℵ2. Its proof thins along the root
  coordinates using the Nešetřil–Rödl partition theorem.
- **Thm 4.** A K(4)-free graph X with Chr(X) > 2^ℵ0 has an uncountably chromatic triangle-free
  subgraph. For strongly compact κ, a K(4)-free X with Chr(X) = κ has a triangle-free κ-chromatic
  subgraph.
- **p. 697.** The diagonal form ("every κ-chromatic graph contains a κ-chromatic triangle-free
  subgraph") is an old Erdős–Hajnal problem. Rödl settled κ = ℵ0.

**P. Komjáth, survey [Ko11]** (we read it in full).
- **§3:** "Erdős asked if it is true that every uncountably chromatic graph contains an uncountably
  chromatic triangle-free subgraph. A few minutes after he had heard the problem, Shelah disproved
  this. He constructed a model of set theory in which a graph X with |X| = Chr(X) = ℵ1 exists, such
  that each triangle-free subgraph of X is countably chromatic. After this, we gave a model in which an
  X as above exists which does not even contain a K4 [KS88]."
- **§2** states Galvin's question: "Is it true that if X is a graph with κ < λ = Chr(X) then there
  exists a subgraph Y of X with Chr(Y) = κ?"
  - **Negative.** Komjáth [Ko88] proved consistent "there is a graph X with |X| = Chr(X) = ℵ2 which
    does not have a subgraph Y (induced or not) with Chr(Y) = ℵ1".
  - **Positive.** Under V = L, Shelah [Sh:347] proved two things. First, "if … X is a graph with
    |X| < κ^{+κ} and Chr(X) > κ then there is an induced subgraph Y of X with Chr(Y) = κ". Second,
    "if X is a graph with |X| = Chr(X) = ℵ2, then there is a subgraph Y such that Chr(Y) = ℵ1".
- §2 also cites [Ko02]: for closed A, a ccc forcing adds X with I(X) = A (see the Update).
- The survey has nothing on graphs of size > ℵ1 with all triangle-free subgraphs countably chromatic,
  and nothing on Sierpiński graphs.

**P. Komjáth, "The Erdős–Hajnal problem list" [Ko25]**, Bull. Symbolic Logic 31 (2025), 418–461.
- It is the current reference list for these questions.
- We could not read its text. When we checked, the publisher's page offered only purchase or
  institutional access, and the DOI link refused automated access. We saw only its abstract and
  reference list.
- Secondary summaries say:
  - Problem 45(A) is the diagonal form (every graph of infinite chromatic number κ has a triangle-free
    subgraph of chromatic number κ), consistently false by Komjáth–Shelah;
  - 45(B) is Rödl's finite version;
  - Problem 41 concerns incompactness (Baumgartner, Foreman–Laver, Todorcevic, Rinot).
- **We could not check whether it already contains any of our claims.**

**P. Komjáth [Ko88]**, Israel J. Math. 61 (1988).
- As quoted above from [Ko11], it gives a consistent ℵ2-chromatic graph of size ℵ2 with no
  ℵ1-chromatic subgraph at all. So λ = ℵ2 can fail for κ = ℵ1.
- FC's `739.lean` records the model as having 2^ℵ0 = ℵ3.
- We know this paper only through its abstract, its zbMATH review, [Ko11] and [Sh:347].

**S. Shelah [Sh:347]**, "Incompactness for chromatic numbers of graphs" (1990). We read §0 and
§§3–5 in the scan.
- **§0.** "Galvin [9] observed that it is not obvious whether or not an ℵ2-chromatic graph should
  contain an ℵ1-chromatic subgraph. Komjáth showed that this is in fact independent ([10]). Here we
  show that, e.g. under V = L, no counterexample of size ℵ2 exists." This is the "Shelah 1990" result
  recorded in FC's `739.lean`.
- **§3, "Large gaps in regular cardinals under V = L".** Thm 3.1 gives, in L, for every cardinal κ a
  graph G on κ⁺ with Chr(G) = κ⁺ whose initial segments are countably chromatic. In the words of §0:
  "for every regular non-weakly compact κ there is a graph G on κ, with Chr(G) = κ, such that every
  smaller subgraph is countably chromatic".
- **§4, "Non-spanned subgraphs", Thm 4.1:** "(V = L) If G is a graph on λ = cf(λ) > ω with
  Chr(G) ≥ θ ≥ ω and, for every α < λ we have Chr(G↾α) < θ, then there exists a subgraph G′ of G with
  Chr(G′) = θ."

**J. Land (2026, for #740).** In ZFC, a graph of chromatic number ℵ1 whose triangle-free subgraphs are
all countably chromatic. FC `740.lean` records #740 as solved, with a Lean proof in the Palomar
registry.

**Juan Beltran**, erdosproblemaday.com submission
[7mjpvq](https://erdosproblemaday.com/submission/7mjpvq) (27 Dec 2026, VERIFIED by the site, with
Lean).
- Land's construction works for every successor κ = θ⁺. No λ ≤ κ works, and the least witness, if
  any, is a successor ≥ κ⁺.
- The submission also asks open questions. Its question (c) is the one answered here (§4.2).

**erdosproblemaday.com working report** [/report/1175](https://erdosproblemaday.com/report/1175):
- the K_q-free hierarchy;
- the clique lemma: a graph containing K_κ has an exactly κ-chromatic triangle-free subgraph, by the
  Erdős–Rado graph [ER60];
- a reduction of the exact-κ case, on finite-clique hosts, to triangle-free interpolation at κ. This
  step is marked [c], not proved.

**DotCSV**, submission [rrzjvv](https://erdosproblemaday.com/submission/rrzjvv) (18 Dec 2026; site
verdict PARTIAL).
- From large cardinals (an inaccessible limit of measurables, for all κ at once), a model of ZFC + CH.
  In it, every graph with χ > 2^{<κ} has a triangle-free subgraph of chromatic number κ.
- At κ = ℵ1, every λ ≥ ℵ2 is a witness there.
- The site checked the one-stage engine (one measurable, CH, the pair (ℵ2, ℵ1)), not the iteration.

**Daniel Seijo**, submission [eeam0i](https://erdosproblemaday.com/submission/eeam0i) for #739
(VERIFIED by the site, 27 Dec 2026). Consistently with CH and 2^ℵ1 = ℵ3, some graph of size and
chromatic number ℵ2 has no subgraph of chromatic number ℵ1.

**Ruth Wang**,
[Hatsuyuki-Ruth/relative-consistency](https://github.com/Hatsuyuki-Ruth/relative-consistency/tree/c13de4111047c68b98cbfe97a5f552a29810239d/erdos-739-gch)
at c13de41: a Lean proof prepared with GPT-6.3 Astra, and the draft "Chromatic gaps at double
successors under GCH".
- **Thm 1.** If ZFC is consistent, so is ZFC + GCH + "some triangle-free graph on ω2 has chromatic
  number ℵ2, and none of its subgraphs has chromatic number ℵ1". This is the Lean-checked part; the
  site rebuilt it in its #739 write-up of 28 Dec 2026.
- **Thms 8 and 9 (informal, not checked by us).** The same gap at (θ⁺⁺, θ⁺) for every infinite θ,
  and over L all such gaps at once.

**Erdős–Hajnal 1978 [EH78]** (we read the scan; see §4.2 for exact quotes):
- Def. 0.6 names and defines *Sierpiński graphs*.
- p. 208 records a "well-known fact" about ω1-real-Sierpiński graphs.
- Prop. 2.3 proves the negative partition relation κ ↛ ([κ,κ])² for certain Sierpiński graphs.
- Lemma 3.4: the comparability graph of the complete binary ω-tree is not a Sierpiński graph.

**Erdős–Hajnal 1985 [EH85]**, Discrete Math. 53, p. 284. It poses the finite girth question: is there
f_k(n) such that χ(G) = f_k(n) forces a subgraph of chromatic number n and girth ≥ k? Nešetřil–Rödl
did k = 4. The paper adds: "The infinite version of this problem is unsolved."

**Lambie-Hanson–Soukup [LHS20]**, arXiv:2002.02480 (2020).
- **Problem 5.8 (Erdős).** Is there, in ZFC, a graph of uncountable chromatic number all of whose
  triangle-free subgraphs are countably chromatic? They record that the answer is consistently yes
  (Komjáth–Shelah). Land's 2026 construction gives such a graph in ZFC.
- **Problem 5.9.** For strongly inaccessible κ and χ(G) = κ, does G have, for each λ < κ, a
  triangle-free subgraph of chromatic number ≥ λ?
- **§5** cites Komjáth–Shelah: if χ(G) ≥ 𝔠⁺, then G contains a K4 or an uncountably chromatic
  triangle-free subgraph.

**Classical tools:**
- the Erdős–Rado triangle-free graph ER_κ on κ with χ = κ [ER60];
- the Erdős–Dushnik–Miller theorem κ → (κ, ω)² [DM41];
- Ramsey's theorem [Ra30];
- the Δ-system lemma;
- finite-support iterations of ccc forcings.

## 3. Notation

- Graphs are simple. "Subgraph" means a not necessarily induced subgraph. G[Y] is the induced subgraph
  on Y, and χ is the chromatic number.
- An ideal 𝓘 on a set A is κ-complete if it is closed under unions of fewer than κ members.
- ER_κ is a triangle-free graph on κ with χ(ER_κ) = κ [ER60].
- **Sierpiński graphs [EH78, Def. 0.6(a)].** Let X carry a well-order <_w and a linear order <_r.
  - The Sierpiński graph S(w,r) on X joins x ≠ y iff (x <_w y ⇔ x <_r y), that is, iff the two orders
    agree on {x,y}.
  - Equivalently, S(w,r) is the comparability graph of the partial order P = <_w ∩ <_r.
  - Our working notes called it an "agreement graph".
- **Sierpiński's graph** (singular) is the instance on ℝ used in 7mjpvq: <_r is the usual order, and
  <_w is a well-order of ℝ of type 𝔠.

## 4. Results

### 4.1 Lemma B (blow-up lemma)

**Lemma B.** Let G be a graph and κ a regular uncountable cardinal. Suppose:
- A_ξ (ξ < κ) are pairwise disjoint subsets of V(G);
- each A_ξ carries a κ-complete ideal 𝓘_ξ with A_ξ ∉ 𝓘_ξ. A subset of A_ξ is *positive* if it is not
  in 𝓘_ξ;
- E is a graph on κ with χ(E) = κ;
- (density) for every edge ξξ′ of E and all positive B ⊆ A_ξ, B′ ⊆ A_ξ′, some G-edge joins B and B′.

Let H be the subgraph of G whose edges are all the G-edges between A_ξ and A_ξ′ with ξξ′ ∈ E. Then
χ(H) = κ. If E is triangle-free (for example E = ER_κ), or if G is triangle-free (and then any E is
allowed, for example K_κ), then H is triangle-free.

*Proof.*
- **Triangles.** H has no edge inside a column, since E has no loops. So a triangle of H has its three
  vertices in three distinct columns, pairwise joined by E-edges, which is a triangle of E. If instead
  G is triangle-free, then so is H ⊆ G.
- **χ(H) ≤ κ.** Let e be a proper κ-colouring of E. Colour each vertex of A_ξ by e(ξ); this is well
  defined because the columns are disjoint. Vertices outside ⋃A_ξ are isolated in H. Every H-edge
  joins A_ξ to A_ξ′ with ξξ′ ∈ E, so e(ξ) ≠ e(ξ′).
- **χ(H) ≥ κ.** Let d properly colour H with θ < κ colours.
  - A_ξ is the union of θ colour classes. By κ-completeness some class is positive in A_ξ; call its
    colour n(ξ).
  - Since χ(E) > θ, the map ξ ↦ n(ξ) is not a proper colouring of E. So some edge ξξ′ ∈ E has
    n(ξ) = n(ξ′) = n.
  - Density gives a G-edge xy with x ∈ A_ξ, y ∈ A_ξ′ and d(x) = d(y) = n. It is an H-edge, which is a
    contradiction. ∎

Remarks:
- Lemma B uses only κ-completeness. Regularity enters through the ideals used below: [A]^{<κ} is
  κ-complete only for regular κ. GCH is not used.
- H is a non-induced subgraph, which is what #1175 allows.
- **Clique lemma as a special case.** Use singleton columns with the ideal {∅}, inside a K_κ ⊆ G. This
  is the clique lemma of the site's report.
- **Ideals used below:** [A_ξ]^{<κ} for |A_ξ| = κ (§4.2), and "not coinitial in a cut" (§4.3).

### 4.2 Corollary B2, and Beltran's question (c)

**Key claim.** Let κ be regular uncountable. Let Y ⊆ X be such that w↾Y has order type κ and
(Y, <_r) has no strictly decreasing κ-sequence. Then any two disjoint B, B′ ⊆ Y of size κ are joined by
an edge of S(w,r).

*Proof.* Suppose not: every x ∈ B and y ∈ B′ disagree, that is, x <_w y ⇔ x >_r y.
- For y ∈ B′, {x ∈ B : x >_r y} = {x ∈ B : x <_w y}. This has size < κ, because it lies in a proper
  initial segment of the type-κ order w↾Y.
- Let D = {z : |{x ∈ B : x >_r z}| = κ}. D is an <_r-initial segment, and B′ ∩ D = ∅ by the previous
  line.
- **|B ∖ D| < κ.** Suppose not. Choose x_ξ ∈ B ∖ D (ξ < κ) with x_ξ not ≥_r any earlier x_η.
  - This is possible: each x_η ∉ D has fewer than κ points of B above it, and a union of fewer than κ
    sets of size < κ has size < κ (κ regular).
  - Since <_r is linear, "not ≥_r" means "<_r". So the x_ξ form a strictly decreasing κ-sequence in
    (Y, <_r), a contradiction.
  - Hence |B ∩ D| = κ.
- Symmetrically, let D′ = {z : |{y ∈ B′ : y >_r z}| = κ}. Then B ∩ D′ = ∅ and |B′ ∩ D′| = κ: for
  x ∈ B, {y ∈ B′ : y >_r x} = {y ∈ B′ : y <_w x}.
- D and D′ are initial segments of one linear order, so one contains the other.
  - If D ⊆ D′, then B ∩ D ⊆ B ∩ D′ = ∅.
  - If D′ ⊆ D, then B′ ∩ D′ ⊆ B′ ∩ D = ∅.
  - Either way a set of size κ is empty, a contradiction. ∎

The referee gave an independent cross-check for the reals and κ = ℵ1. Each y ∈ B′ has only countably
many points of B above it, and symmetrically. By transitivity every x ∈ B has co-countably many points
of B below it, which is impossible for an uncountable set of reals.

**Corollary B2.** Under the same hypotheses, S(w,r)[Y] has a triangle-free subgraph with χ exactly κ.

*Proof.* Split Y into κ disjoint pieces A_ξ of size κ, with the ideals 𝓘_ξ = [A_ξ]^{<κ}. They are
κ-complete because κ is regular, and the positive sets are those of size κ. Density holds for every
pair of pieces by the key claim. Apply Lemma B with E = ER_κ. ∎

**Credit, and folklore-risk (high).** We checked [EH78] in its scan (pp. 206–208, 211, 213–214).
- **Def. 0.6(a):** "We say that a graph 𝒢 = (g,G) is a *Sierpiński graph* if there exist a
  well-ordering ≺0 and an ordering ≺1 of g such that G = {{x,y} : x ≺0 y ⇔ x ≺1 y}." This is S(w,r).
  **Def. 0.6(b):** an *ω1 real-Sierpiński graph* has a set of reals as vertices, an ω1-type
  well-ordering as ≺0, and the natural ordering as ≺1.
- **p. 208:** "It is a well-known fact that all ω1real-Sierpinski graphs establish ℵ1 ↛ ([ℵ1,ℵ1])²."
  - By Def. 0.1(e), Def. 0.4(a) and the shorthand of Def. 0.1, a graph on κ vertices establishes
    κ ↛ ([κ,κ])² if neither it nor its complement contains a complete (κ,κ)-bipartite graph as a
    subgraph.
  - "The complement contains none" says that any two disjoint sets of size κ are joined by an edge.
  - So the key claim, for the reals and κ = ℵ1, is half of this well-known fact.
- **Prop. 2.3:** "Assume (κ, ≺1) is an ordered set [with no well-ordered and no reversely well-ordered
  subset of cardinality κ] and let 𝒢 = (κ, G) be the Sierpiński graph obtained by choosing ≺0 as the
  natural well-ordering of κ. Then 𝒢 establishes κ ↛ ([κ,κ])²."
  - Its complement half is the key claim for general regular κ, under a stronger hypothesis: Prop. 2.3
    also excludes r-increasing κ-sequences.
  - Hanf's theorem is quoted there only to produce such orders when κ ↛ (κ)².
- **The remaining case of B2 is trivial.** If Y has an r-increasing κ-sequence, the Erdős–Dushnik–Miller
  theorem gives a w-increasing κ-subsequence. That is a κ-clique of S(w,r), and the clique lemma
  finishes.
- **What EH78 is about.** EH78 prove negative partition relations and embedding theorems for countable
  graphs. In the parts we read, nothing concerns triangle-free subgraphs or chromatic number.
  - B2 uses their density ingredient for a different conclusion, through Lemma B and the Erdős–Rado
    graph.
  - We found no statement of B2's triangle-free conclusion, or of an answer to (c), anywhere (§8).
  - B2 should be read as an easy observation built on EH78 and [ER60], not as a new theorem.

**Answer to Beltran's question (c) (7mjpvq).**

The question, paraphrased from the Spanish: under ¬CH, are all triangle-free subgraphs of Sierpiński's
graph countably chromatic? That graph joins two reals when the usual order agrees with a fixed
well-order of ℝ of type 𝔠.

**Answer: no, in ZFC.**
- **Regular κ.** Let κ ≤ 𝔠 be regular uncountable, and let Y be the first κ reals of the well-order.
  - (ℝ, <) has no uncountable strictly decreasing sequence: a rational between consecutive terms gives
    an injection into ℚ.
  - So B2 gives a triangle-free subgraph with χ exactly κ. For κ = ℵ1 it is not countably chromatic.
- **Singular κ ≤ 𝔠.**
  - Choose regular uncountable κ_i (i < cf κ), increasing and cofinal in κ, with κ_i > sup_{j<i} κ_j.
  - Let Y_i be the interval of the well-order from position sup_{j<i} κ_j to position κ_i. It has type
    κ_i, and the Y_i are pairwise disjoint.
  - The disjoint union of the B2 subgraphs of the Y_i is triangle-free, with χ = sup_i κ_i = κ.
- **Robustness.**
  - The answer does not depend on CH.
  - It is the same for the "disagreement" graph (the classical Sierpiński colouring): reverse <_r, and
    note that (ℝ, >) also has no uncountable decreasing sequence.
- **"Subgraph".** We use the non-induced notion of FC and of 7mjpvq. Under an induced reading the answer
  would trivially be "yes". A triangle-free induced subgraph of a comparability graph has no 3-element
  chain, so it is the union of two antichains and has χ ≤ 2.
- **Consequence.** Every induced subgraph of Sierpiński's graph on uncountably many reals has a
  triangle-free subgraph of chromatic number exactly ℵ1 (apply B2 to its first ℵ1 points in <_w). So
  Sierpiński's graph cannot be used to show that the witnesses for ℵ1 must exceed 𝔠.

### 4.3 Theorem W (Sierpiński graphs whose well-order has type κ)

**Theorem W.** Let κ = ν⁺ be an uncountable successor cardinal. Let X carry a well-order <_w of type κ
and a linear order <_r, and let A = S(w,r). If χ(A) = κ, then A has a triangle-free subgraph with χ
exactly κ.

**Terminology.**
- A *κ-antichain* is a set Z ⊆ X of size κ which, enumerated in <_w-increasing order, is
  <_r-decreasing (type κ^op in <_r). It is independent in A.
- Its *cut* c(Z) is given by its upper part U(c) = {x ∈ X : x ≥_r z for some z ∈ Z}, the
  <_r-upward closure of Z.
- Z is coinitial in U(c). Since κ is regular, fewer than κ elements of U(c) have a common strict
  <_r-lower bound in Z, and U(c) has coinitiality exactly κ.
- Cuts are linearly ordered by c ≤ c′ iff U(c) ⊇ U(c′). Let 𝒞 be the set of cuts of κ-antichains.

*Proof.* There are three cases.

**Case A: some Y ⊆ X of size κ has no strictly <_r-decreasing κ-sequence.** Then w↾Y has type κ, since κ
is an initial ordinal. κ is regular, so B2 applies.

**Otherwise every κ-subset of X contains a κ-antichain.**
- By assumption it contains an <_r-decreasing κ-sequence.
- Colour each pair of indices by whether <_w agrees with the index order. By Erdős–Dushnik–Miller
  κ → (κ, ω)², and since <_w has no infinite decreasing sequence, there is a <_w-increasing
  κ-subsequence. Direct thinning by regularity also works.

**Case B1: |𝒞| ≥ κ.**
- Choose κ-antichains Z′_ξ (ξ < κ) with pairwise distinct cuts c_ξ.
- **Disjointness.** Thin them to pairwise disjoint Z_ξ ⊆ Z′_ξ, each still coinitial in U(c_ξ).
  - Enumerate κ × κ in type κ.
  - At step (ξ, i), pick an element of Z′_ξ not used so far that lies below the i-th element of Z′_ξ.
  - This is possible because fewer than κ elements have been used, and every tail of Z′_ξ has κ
    elements.
- **Ideals.** Let 𝓘_ξ be the subsets of Z_ξ that are not coinitial in U(c_ξ).
  - It is κ-complete: if fewer than κ sets each miss some u_n ∈ U(c_ξ), a common lower bound of the
    u_n in U(c_ξ) is missed by their union.
  - A positive set has size κ, since it is a coinitial subset of a set of coinitiality κ. So it is
    <_w-unbounded, because <_w has type κ.
- **Density for ξ ≠ ξ′.** Say U(c_ξ) ⊋ U(c_ξ′). Let B ⊆ Z_ξ and B′ ⊆ Z_ξ′ be positive.
  - Pick u ∈ U(c_ξ) ∖ U(c_ξ′). Then pick x ∈ B with x ≤_r u; so x ∉ U(c_ξ′).
  - Pick y ∈ B′ with y >_w x. Then y ∈ U(c_ξ′) and x ∉ U(c_ξ′), so y >_r x by upward closure.
  - Thus x <_P y, which is an edge of A.
  - The case U(c_ξ) ⊊ U(c_ξ′) is symmetric.
- Lemma B with E = ER_κ finishes. Case B1 does not use χ(A) ≥ κ.

**Case B2: |𝒞| < κ. We show χ(A) < κ, a contradiction.**

For x ∈ X let D_x = {c ∈ 𝒞 : x ∈ U(c)}. The fibres of x ↦ D_x are the *blocks*.
- Each block is <_r-convex: if x <_r y <_r z, then D_x ⊆ D_y ⊆ D_z.
- Two distinct blocks are separated by a cut in 𝒞: some c ∈ 𝒞 has the higher block inside U(c) and the
  lower one outside.
- A block is *big* if it has size κ, and *small* otherwise.
- The number of blocks need not be ≤ |𝒞| + 1. If 𝒞 is ordered like ℚ there can be many more. The proof
  never counts blocks by |𝒞|: (i) counts only big blocks, and (v) never counts small ones.

- **(i) Big blocks.**
  - Each big block b contains a κ-antichain Z, by the case hypothesis; put c = c(Z).
  - D is constant on b and Z ⊆ b ∩ U(c), so b ⊆ U(c). Since Z ⊆ b is coinitial in U(c), so is b.
  - *Uniqueness of c.* Suppose c′ ≠ c also had b ⊆ U(c′), with b coinitial in U(c′). Say
    U(c) ⊋ U(c′) (the other case is symmetric). Pick u ∈ U(c) ∖ U(c′). Coinitiality of b in U(c) gives
    x ∈ b with x ≤_r u, so x ∉ U(c′), a contradiction. Write B_c for b.
  - *Injectivity of b ↦ c.* Let b, b′ be big blocks with the same c. Take x ∈ b. Coinitiality gives
    y ∈ b′ with y ≤_r x, and then x′ ∈ b with x′ ≤_r y. By convexity y ∈ b, so b and b′ meet, and
    being fibres they are equal.
  - Hence there are at most |𝒞| < κ big blocks.
- **(ii) The union S of the small blocks has size < κ.**
  - Otherwise S contains a κ-antichain Z.
  - If Z met fewer than κ blocks, regularity would put κ points of Z into one block. That block would
    be big, not small.
  - So Z meets κ blocks. *These give κ distinct cuts* (this justification was added after review; the
    implication is false for arbitrary families of blocks):
    - Z has <_r-type κ^op and the blocks are convex, so the preimages of the blocks met by Z are
      intervals of κ.
    - Hence the blocks met by Z form an <_r-decreasing sequence (b_α)_{α<κ}, indexed by an ordinal of
      size κ, which is κ itself.
    - Let c_α ∈ 𝒞 separate b_α from b_{α+1}. Then U(c_α) ⊇ b_α.
    - For β < α, U(c_β) misses b_{β+1}, hence (being upward closed) misses the lower block b_α.
    - So the c_α are pairwise distinct. That gives κ distinct members of 𝒞, contradicting |𝒞| < κ.
- **(iii) In B_c every final segment {x ∈ B_c : x ≥_r u} has size < κ.**
  - Otherwise it contains a κ-antichain Z′.
  - All of Z′ lies strictly above u. If u ∈ Z′, the later terms of Z′ would lie below u, outside the
    segment.
  - So u ∉ U(c(Z′)), while Z′ ⊆ U(c(Z′)) ∩ B_c. This contradicts the constancy of D on B_c.
- **(iv) Closure points.** Let ⟨b_α : α < κ⟩ enumerate B_c in <_w-order (B_c has type κ in <_w), and
  let I_α = {b_β : β < α}.
  - Let C be the set of α < κ such that I_α is *upward closed in (B_c, <_r)*. C is club.
    - Closed: a union of upward-closed sets is upward closed.
    - Unbounded: given α_0, the upward closure of I_{α_0} within B_c is a union of fewer than κ sets of
      size < κ, by (iii). So it has size < κ and lies inside some I_{α_1}. Iterating ω times, the
      supremum α_ω is < κ because cf κ > ω, and I_{α_ω} is upward closed.
  - Between consecutive points of C we get pieces of size < κ, that is, of size ≤ ν.
  - *No edges across pieces.* Let x be in an earlier piece and y in a later one. Then x <_w y, and
    some I_γ (γ ∈ C) contains x but not y. Since I_γ is upward closed in (B_c, <_r), y <_r x. So the
    orders disagree on {x,y}, and there is no A-edge.
  - Hence A[B_c] is a disjoint union of graphs on ≤ ν vertices, and χ(A[B_c]) ≤ ν. This is the only
    use of κ being a successor.
- **(v) Conclusion.**
  - Colour S with |S| colours, and each A[B_c] with its own palette of ≤ ν colours.
  - This properly colours A with at most |S| + |𝒞|·ν colours. That is a sum of fewer than κ cardinals,
    each < κ, so it is < κ (κ = ν⁺ is regular).
  - This contradicts χ(A) = κ. ∎

Remarks:
- Only Case B2 uses χ(A) ≥ κ; Cases A and B1 give the subgraph outright.
- Successorness is used only in (iv). Weakly inaccessible κ is open here.
- Extreme cases: r = w gives A = K_κ (Case A). r = the reverse of w gives the empty graph (Case B2 with
  one cut, χ = 1).
- Theorem W needs w of type κ. For well-orders of larger type the question stays open (§7).

### 4.4 Theorem F (consistency; extends Komjáth–Shelah 1988, Thm 1, to every λ)

**Theorem F.** Let λ be an uncountable cardinal with 2^λ = λ⁺ (for instance, assume GCH). There is a
ccc forcing P of size λ⁺ such that in V^P:
1. 2^ℵ0 = λ⁺, and all cardinals and cofinalities are preserved;
2. there is a graph X on λ with no uncountable independent set. Hence χ(X↾A) = |A| for every
   uncountable A ⊆ λ, and in particular χ(X) = λ;
3. every triangle-free subgraph of X is countably chromatic.

For each finite r ≥ 3 the same proof gives the same conclusion for K_r-free subgraphs. Use K_r-free in
place of triangle-free and the Ramsey numbers R(r, ·) in place of R(3, ·).

The draft assumed GCH. The referee observed that only 2^λ = λ⁺ is used (point (R5) below).

**Relation to Komjáth–Shelah [KS88].** This is reported by our referee, who read KS88 in full.
- **λ = ℵ1 is known.** For λ = ℵ1, Theorem F is contained in KS88 Thm 1, which reaches the larger
  class of subgraphs without K(ω+1). Theorem F is stronger at λ = ℵ1 only in "no uncountable
  independent set", against KS88's "no stationary independent set".
- **The forcing.** It is the KS88 Thm 1 forcing run for λ⁺ steps:
  - a Cohen graph by finite conditions;
  - a finite-support iteration of finite partial ω-colourings;
  - KS88's dense set of "determined" conditions (KS88 Def. 2 and Lemma 1).
- **The thinning.** The Ramsey thinning in Lemma C below is the technique of KS88 Thm 3, with
  Ramsey's theorem in place of Nešetřil–Rödl.
- **Why every λ works.** Lemma C forbids uncountable independent sets directly, rather than through
  elementary submodels and a regressive function. That is what frees λ from ω1.

**Relation to the concurrent claim (elcontemplador, §2; unchecked by us).**
- **Different models.**
  - Theorem F gives ¬CH (ccc) models in which every μ < 𝔠 fails at κ = ℵ1.
  - The concurrent claim gives one GCH model in which every θ⁺ with θ regular uncountable fails, for
    every target.
- **On the threshold side theirs is stronger**, if correct: it refutes the threshold version for every
  κ, while Theorem F refutes it only below 𝔠.
- **Theorem F's distinct content.**
  - Corollary F3 on the "≥" problem. The concurrent hosts are triangle-free, and Komjáth's 2002 proof
    does not control triangle-free subgraphs, so neither says anything about that problem.
  - A large 𝔠 with every μ < 𝔠 failing, including ℵ_{ω+1}, is not distinct: it follows from
    [Ko02, Thm 3] with Land (see the Update). Under GCH, successors of singular cardinals remain open.

**The forcing.** By recursion on i ≤ λ⁺ we define forcings P_i and, for l < i, P_l-names Ḣ_l.

A condition of P_i is p = (x_p, ⟨c^p_l : l ∈ u_p⟩), where:
- x_p : [s_p]² → 2 for a finite s_p ⊆ λ: a finite graph in which both edges and non-edges are decided;
- u_p ⊆ i is finite, and for l ∈ u_p, c^p_l : d^p_l → ω with d^p_l ⊆ s_p;
- for each l ∈ u_p: p↾l ∈ P_l, and whenever a ≠ b ∈ d^p_l with c^p_l(a) = c^p_l(b), p↾l ⊩ {a,b} ∉ Ḣ_l.

Here p↾l = (x_p, ⟨c^p_m : m ∈ u_p ∩ l⟩). The order is: q ≤ p iff x_q ⊇ x_p, u_q ⊇ u_p, and
c^q_l ⊇ c^p_l for l ∈ u_p. Let P = P_{λ⁺}. The generic graph is
X = {{a,b} : x_p(a,b) = 1 for some p in the generic filter}.

This is the dense set of determined conditions of the finite-support iteration, over the Cohen graph
P_0, of Q_l = finite partial proper ω-colourings of Ḣ_l.

The following points were missing in the draft and were asked for by the referee:
- **(R1) P_l is a complete suborder of P_i (l ≤ i).**
  - Let p ∈ P_i and r ∈ P_l with r ≤ p↾l. Combine x_r, the colourings of r below l, and the
    colourings of p at coordinates ≥ l.
  - By induction on the coordinates l′ ≥ l of p, the restriction of this combination to l′ lies in
    P_{l′} and is ≤ p↾l′. So it forces p's legality requirement at l′.
  - Hence the combination is a condition below both r and p.
- **(R2) Names.** If a bookkept name is not forced to be a triangle-free subgraph of Ẋ, replace it by
  a name for ∅. So 1 ⊩ "Ḣ_l is a triangle-free subgraph of Ẋ" for every l.
- **(R3) Bookkeeping.** Fix a bijection π: λ⁺ → λ⁺ × λ⁺ such that π(l) = (i, j) implies i ≤ l.
  - When P_i has been defined (i < λ⁺), enumerate the nice P_i-names for subsets of [λ]² as
    ⟨Ṅ_{i,j} : j < λ⁺⟩. The count is given below.
  - If π(l) = (i, j), let Ḣ_l be Ṅ_{i,j}, modified as in (R2). It is a P_l-name, since P_i is a complete
    suborder of P_l.
- **Density of "a ∈ d_l".** Given p, a ∈ λ and l < i:
  - first add a to s_p, deciding all new pairs as non-edges;
  - then add l to u_p if necessary;
  - then give a a colour not used by c^p_l.
  Legality is trivial. So the generic c_l colours all of λ.

**Lemma C (clique amalgamation).** Let i ≤ λ⁺ and n < ω. Let ⟨(p_ξ, v_ξ) : ξ < ω1⟩ satisfy p_ξ ∈ P_i
and v_ξ ∈ s_{p_ξ}, with the v_ξ pairwise distinct. Then there are ξ_1, …, ξ_n and q ∈ P_i with
q ≤ p_{ξ_1}, …, p_{ξ_n} such that x_q(v_{ξ_j}, v_{ξ_k}) = 1 for all j ≠ k. So q forces
{v_{ξ_1}, …, v_{ξ_n}} to be a clique of X.

*Proof.* Write p_ξ = (x_ξ, ⟨c_l^ξ : l ∈ u_ξ⟩), with x_ξ defined on [s_ξ]².
- **Thinning.** Pass to an uncountable subfamily on which:
  - the s_ξ form a Δ-system with root R, and the x_ξ agree on [R]²;
  - the u_ξ form a Δ-system with root ρ = {l_1 < … < l_m};
  - for l ∈ ρ, the sets d_l^ξ ∩ R and the maps c_l^ξ↾R do not depend on ξ;
  - v_ξ ∉ R. Only finitely many of the distinct v_ξ lie in the finite set R.

  Each item uniformises finite data, which the Δ-system lemma and pigeonhole allow.
- **Sizes.** Put N_m = n and N_{k−1} = R(3, N_k) for k = m, …, 1. Fix any N_0 indices ξ_j (j ∈ J_0),
  and write s_j, u_j, c_l^j for their data.
- **Graph part q_0.** Let x = ⋃_j x_{ξ_j}, together with:
  - x(v_{ξ_j}, v_{ξ_k}) = 1 for j ≠ k;
  - x(a,b) = 0 for every other pair with a ∈ s_j ∖ R, b ∈ s_k ∖ R, j ≠ k.

  The x's agree on [R]² and the sets s_j ∖ R are pairwise disjoint. So every cross pair is new,
  including the v-pairs (v ∉ R), and x is a function on [⋃_j s_j]². Then q_0 = (x, ∅) ∈ P_0 and
  q_0 ≤ p_{ξ_j}↾0 for all j.
- **Recursion along the finitely many coordinates** t ∈ ⋃_{j∈J_0} u_j, in increasing order.
  - We keep a set J ⊆ J_0 and a condition q ∈ P_t with q ≤ p_{ξ_j}↾t for all j ∈ J, starting with
    J = J_0 and q = q_0.
  - Since t runs through all coordinates of the p_{ξ_j}, these inequalities carry over from one
    coordinate to the next.
  - *t ∉ ρ.* Then t ∈ u_j for exactly one j.
    - If j ∈ J, add c_t^j to q at coordinate t. This is legal: q ≤ p_{ξ_j}↾t, and the requirement is
      forced by p_{ξ_j}↾t.
    - If j is dropped later, this colouring stays in q and remains legal, since later steps only
      extend.
  - *t = l_k ∈ ρ.*
    - Extend q to q′ ∈ P_t deciding, for all distinct j, j′ ∈ J, whether {v_{ξ_j}, v_{ξ_j′}} ∈ Ḣ_t.
      The decided graph T on J is triangle-free, because q′ ⊩ "Ḣ_t is triangle-free" (R2).
    - q′ decides no new x-values between the sets s_j ∖ R, because q_0 already decided all those pairs.
    - |J| = N_{k−1} = R(3, N_k) and T has no triangle, so some J′ ⊆ J with |J′| = N_k is independent in
      T.
    - Add c = ⋃_{j∈J′} c_t^j at coordinate t. It is a function, by the thinning.
    - *Legality.* Let a ≠ b ∈ dom c have the same colour.
      - Both in one d_t^j: forced by p_{ξ_j}↾t ≥ q′. A pair meeting R lies in one d_t^j, because a point
        of R is in every d_t^j or in none.
      - a ∈ s_j ∖ R, b ∈ s_{j′} ∖ R, j ≠ j′, {a,b} ≠ {v_{ξ_j}, v_{ξ_j′}}: then x(a,b) = 0, so
        {a,b} ∉ X ⊇ Ḣ_t.
      - {a,b} = {v_{ξ_j}, v_{ξ_j′}}: this is not a T-edge, so q′ ⊩ {a,b} ∉ Ḣ_t.
    - Replace J by J′. Dropped indices put no vertices outside R into dom c_t.
- **End.** |J| = N_m = n, q ≤ p_{ξ_j} for every j ∈ J, and the v's form a clique already in q_0. ∎

The recursion runs over finitely many coordinates, not over i, so limit stages of any cofinality need no
separate case. Lemma C uses only that conditions can be extended to decide finitely many statements. It
does not use ccc, so it can be used to prove ccc.

**Consequences.**
- **ccc.** Let p_ξ ∈ P_i (ξ < ω1). Extend each p_ξ by a vertex v_ξ ∉ s_{p_ξ}, deciding all new pairs as
  non-edges, with the v_ξ pairwise distinct. Lemma C with n = 2 gives a common extension of two of them.
- **No uncountable independent set.**
  - Suppose p forces İ to be an uncountable independent set.
  - Choose p_ξ ≤ p and pairwise distinct v_ξ ∈ s_{p_ξ} with p_ξ ⊩ v_ξ ∈ İ.
  - Lemma C with n = 2 gives a condition forcing an X-edge inside İ, a contradiction.
- **χ(X↾A) = |A| for uncountable A ⊆ λ.**
  - Every colour class is independent, hence countable.
  - So θ < |A| colours cover at most θ·ℵ0 < |A| points.
  - This works for regular and singular |A| alike.
- **Every triangle-free H ⊆ X is countably chromatic.**
  - H ⊆ [λ]² has a nice name built from λ countable antichains (ccc).
  - Its support has size ≤ λ < cf(λ⁺), so it is a P_i-name for some i < λ⁺.
  - For i < λ⁺, |P_i| ≤ λ. So there are at most (λ^ℵ0)^λ = 2^λ = λ⁺ nice P_i-names for subsets of
    [λ]². This is the count needed in (R3).
  - So H = Ḣ_l for some l, and the generic c_l is a proper ω-colouring of H on all of λ: if
    c_l(a) = c_l(b), some condition in the generic filter forces {a,b} ∉ Ḣ_l.
- **Cardinals and the continuum.**
  - P is ccc, so cardinals and cofinalities are preserved.
  - 2^ℵ0 ≤ λ⁺: count nice names for reals, (λ⁺)^ℵ0 = λ⁺, using 2^λ = λ⁺.
  - **(R4) 2^ℵ0 ≥ λ⁺: each stage adds a real.** Let r: ω → ω be a real in V[G_l].
    - Given a condition, take some n < ω not in d_l, add it to s if needed, and give it a fresh colour
      ≠ r(n). So c_l↾ω ≠ r, and c_l↾ω ∉ V[G_l].
    - For l′ < l, c_{l′}↾ω ∈ V[G_l]. So the reals c_l↾ω (l < λ⁺) are pairwise distinct.
  - Also 2^ν = λ⁺ for every ℵ0 ≤ ν ≤ λ in V^P.
- **(R5) Hypothesis.** Only 2^λ = λ⁺ in V is used: in the name counts above and in (R3). Singular λ,
  including cofinality ω, is fine.

**Corollaries.**
- **F1.** In V^P, for every uncountable μ ≤ λ, the graph X↾μ has chromatic number μ, and all its
  triangle-free subgraphs are countably chromatic.
  - So no uncountable μ < 𝔠 = λ⁺ is a witness for κ = ℵ1, in the exact form or in the threshold form.
    This includes limit and singular μ, and successors of singular cardinals. This consequence, and the
    one in the next bullet, are not new: for λ ≥ ℵ2 they follow from [Ko02, Thm 3] with A = the
    cardinals in [ℵ2, λ], and Land covers μ = ℵ1 (see the Update).
  - Starting from L, where 2^λ = λ⁺ for every λ, we get the following. For every uncountable
    λ = ℵ_α with α as in F2, Con(ZFC) implies Con(ZFC + 𝔠 = λ⁺ + "no uncountable μ < 𝔠 is a witness for
    ℵ1").
- **F2.** Assume ZFC is consistent. Let α be an ordinal definable and absolute for ccc extensions of L,
  for example α = 3, ω+1, ω1+1. Then ZFC does not prove "ℵ_α is a witness for ℵ1".
  - *Proof.* In L take λ = ℵ_α. P preserves cardinals, so apply F1.
  - Not new. ℵ1 fails in ZFC (Land), and ℵ2 was known to fail consistently (Komjáth 1988, Seijo,
    Wang). For α ≥ 2, [Ko02, Thm 3] with A = {ℵ_α} (ℵ_α regular) or A = the cardinals in [ℵ2, ℵ_α] gives a ccc
    model in which some ℵ_α-chromatic graph has no ℵ1-chromatic subgraph at all.
- **F3 (on the "≥" problem; reworded after review).** Theorem F shows the following: no ZFC theorem of
  the form "every graph G with χ(G) ≥ θ has a triangle-free subgraph of uncountable chromatic number"
  can have θ *provably* below 𝔠. In the model of Theorem F, every uncountable θ < 𝔠 = λ⁺ fails: take
  G = X.
  - It does **not** show that ZFC proves that such a θ must be ≥ 𝔠. For example, models in which 𝔠 is a
    limit cardinal are not touched.
  - For K4-free hosts the matching picture is already in KS88. Thm 3 (a K4-free X on ω1, with
    𝔠 = ℵ2) and Thm 4 (χ > 𝔠 suffices) pin the K4-free threshold at the continuum when 𝔠 = ℵ2, except
    for μ = 𝔠 itself.
- **F4.** In the model of Theorem F, every witness for ℵ1 (if there is one) is ≥ 𝔠 = λ⁺, and λ is any
  uncountable cardinal with 2^λ = λ⁺ in the ground model.
  - As with F1, this already follows from [Ko02, Thm 3] with Land (see the Update).
  - This complements §4.2: Sierpiński's graph cannot show, in ZFC, that witnesses must exceed 𝔠. But
    "every witness is ≥ 𝔠" is consistent with a large continuum.
  - Whether 𝔠 itself is a witness in this model (or in Komjáth's) is open. The iteration catches only graphs on λ, since
    it needs cofinality above |X|.

**Remarks.**
- The X of Theorem F is not K4-free. The amalgamation creates finite cliques, and a vertex of the root R
  joined to all the v's, together with a triangle of v's, gives a K4. KS88 Thm 3 avoids this with a
  regressive function. A K4-free version for λ > ℵ1 was not attempted.
- Theorem F says nothing about μ ≥ 𝔠 in its models.

### 4.5 Consistency checks (from the referee reports)

- **Shift graphs in Theorem F's model.** There 2^ν = λ⁺ for all ℵ0 ≤ ν ≤ λ.
  - So χ(Sh_2(μ)) ≤ ℵ0 for μ ≤ λ⁺, and χ(Sh_2(μ)) ≥ λ⁺ = 𝔠 otherwise.
  - So no shift graph has chromatic number in [ℵ1, λ], and Theorem F and our Corollary′ (uepndq) talk
    about disjoint ranges.
- **KS88 Thm 4.** The X of Theorem F has K4's and χ = λ < 𝔠. No conflict.
- **DotCSV.** Their model satisfies CH. Theorem F's models have 𝔠 ≥ ℵ2 and refute only μ < 𝔠. Together
  they show that, at κ = ℵ1, the shape "χ > 2^{<κ}" of DotCSV's threshold cannot be lowered to anything
  provably below 𝔠.
- **(ℵ2, ℵ1).**
  - Theorem F with λ ≥ ℵ2 gives one more model where ℵ2 is not a witness, with 𝔠 ≥ ℵ3.
  - With λ = ℵ1 it gives 𝔠 = ℵ2 and says nothing about ℵ2.
  - Both are consistent with DotCSV's positive CH model.
- **Land.** F1 at μ = ℵ1 is redundant, since ℵ1 fails in ZFC.
  - Land's graph is the comparability graph of a tree in which every node has at least two immediate
    successors.
  - By [EH78, Lemma 3.4] ("The projection of T_0 is not a Sierpiński graph", T_0 the complete binary
    ω-tree), and since Sierpiński graphs are closed under induced subgraphs, Land's graph is not a
    Sierpiński graph. This is the referee's observation.
  - So B2 and Theorem W do not conflict with it.
- **Wang and Komjáth.** Their interpolation failures concern hosts with χ > κ, while Theorem W
  concerns χ = κ. No conflict.

## 5. Map at κ = ℵ1

Here 𝔠 = 2^ℵ0. A *witness* is a μ such that every graph of chromatic number μ has a triangle-free
subgraph of chromatic number exactly ℵ1.

| Candidate witness μ for κ = ℵ1 | What is known | Who |
|---|---|---|
| μ = ℵ1 | Not a witness, in ZFC. | Land (#740); Beltran (7mjpvq), for every successor κ and all μ ≤ κ |
| limit μ | Never the least witness. | Beltran (7mjpvq) |
| μ = ℵ2 | Independent, relative to a measurable. A witness in a CH model. Not a witness: with 2^ℵ0 = ℵ3 (no exactly ℵ1-chromatic subgraph at all); with CH + 2^ℵ1 = ℵ3; under GCH (triangle-free host); and with 𝔠 = λ⁺, λ ≥ ℵ2. | Positive: DotCSV (one stage, checked by the site). Negative: Komjáth 1988 [Ko88, Ko11 §2]; Seijo; Wang (Thm 1, Lean); Komjáth 2002 [Ko02]; Theorem F |
| μ = θ⁺ with θ regular uncountable (ℵ2, ℵ3, …, ℵ_{ω+2}, …) | *Claimed, unchecked by us:* in one GCH model all of them fail at once, with triangle-free hosts. Each is also consistently not a witness with a large continuum ([Ko02] Thm 3, A = {μ}: no ℵ1-chromatic subgraph at all; also Theorem F). | Komjáth 2002; elcontemplador (concurrent); Theorem F |
| μ = successor of a singular cardinal (ℵ_{ω+1}, ℵ_{ω1+1}, …) | Each fixed absolute one is consistently not a witness, with 𝔠 > μ ([Ko02] Thm 3, A = {μ}: no ℵ1-chromatic subgraph at all; also Theorem F). Under GCH: open. If the concurrent claim holds, these are the only possible witnesses in its model, the first being ℵ_{ω+1}. | Komjáth 2002; Theorem F; elcontemplador |
| every uncountable μ < 𝔠, at once | Consistently none is a witness, with 𝔠 = λ⁺ for any uncountable λ (¬CH): [Ko02] Thm 3 with A = the cardinals in [ℵ2, λ], plus Land; also Theorem F. | Komjáth 2002, Land; Theorem F; for λ = ℵ1, Land alone (earlier, KS88 Thm 1) |
| μ ≥ 𝔠 with ¬CH | As far as we found, no model is known in which such a μ fails. Open even at μ = 𝔠 in Theorem F's models. | — |
| all μ ≥ ℵ2, at once | Consistently all are witnesses (CH, from large cardinals; the iteration is only partly checked). | DotCSV |
| under V = L | Every graph with \|X\| = Chr(X) = ℵ2 has an ℵ1-chromatic subgraph. So triangle-free hosts of size ℵ2 cannot refute μ = ℵ2 in L. More generally, graphs on a regular λ whose initial segments are countably chromatic have exactly ℵ1-chromatic subgraphs (Thm 4.1). Whether any μ is a witness in L is open. | Sh:347 (§0, Thm 4.1); Ko11 §2 |

By Beltran, the least witness, if any, is a successor. So a model with no witness at all needs only
every successor μ to fail. No such model is known.
- If the concurrent claim holds, a GCH model is missing only the successors of singular cardinals.
- Komjáth's 2002 models and Theorem F's are missing everything from 𝔠 up.

**The window at κ = ℵ1 is not tight.** For general graphs it is not a window at all.
- **Below.** Consistent failure is known for every μ < 𝔠 (Komjáth 2002 with Land; also Theorem F, ¬CH)
  and for ℵ2 (Komjáth 1988, Seijo, Wang). It is claimed, unchecked, for every successor of a regular cardinal under GCH (elcontemplador).
- **Above.** Our Theorem S⁺ (uepndq) covers only shift graphs.
  - At κ = ℵ1, χ(Sh_2(μ)) ≥ ℵ1 iff μ > 𝔠. So S⁺ says that shift graphs witness themselves, and it gives
    no bound for arbitrary hosts.
  - For general graphs no ZFC upper bound on the least witness is known. It would need (G1) and (G2)
    (§7).
- Theorem F and Theorem S⁺ do **not** pin the answer down.

**Host classes that are never counterexamples at κ = ℵ1 (ZFC):**
- shift graphs (uepndq, Corollary′);
- graphs containing K_{ℵ1} (clique lemma);
- Sierpiński graphs containing a set of <_w-type ω1 with no <_r-decreasing ω1-sequence (B2). For
  example, every induced subgraph of Sierpiński's graph on uncountably many reals;
- Sierpiński graphs whose well-order has type ω1 and whose chromatic number is ℵ1 (Theorem W).

For the "≥" form only (some triangle-free subgraph with χ ≥ ℵ1):
- K4-free graphs with χ > 𝔠 (KS88 Thm 4);
- K_q-free graphs, by the site's K_q-free hierarchy.

## 6. Exact relevance to #1175

**PARTIAL. It does not settle the problem.**

1. **Beltran's question (c) is answered: no, in ZFC.** Sierpiński's graph has triangle-free subgraphs of
   every uncountable chromatic number ≤ 𝔠. Every induced subgraph of it on uncountably many reals has
   one of chromatic number exactly ℵ1.
2. **Sierpiński graphs are not counterexamples** in the cases of B2 and Theorem W.
   - The diagonal form (λ = κ) fails in ZFC for every successor κ (Land, Beltran). By Theorem W it
     holds for Sierpiński graphs whose well-order has type κ.
   - So Land-type counterexamples to the diagonal form cannot be such Sierpiński graphs.
3. **Theorem F, compared with earlier and concurrent work.**
   - Theorem F gives ¬CH (ccc) models in which every μ < 𝔠 fails at κ = ℵ1, with 𝔠 the successor of
     any uncountable λ and including ℵ_{ω+1} (F2). This already follows from Komjáth 2002, Thm 3
     [Ko02], with Land (see the Update).
   - The concurrent GCH claim (elcontemplador; unchecked by us), if correct, is **stronger on the
     threshold side**. It refutes the threshold version for every κ, and kills every θ⁺ with θ regular
     in one model.
   - **Theorem F's distinct content:**
     - the graph itself for λ > ℵ1;
     - F3, on the "≥" problem.
4. **What this does NOT do.**
   - It gives no λ that works for all graphs in ZFC, and no model in which some κ has no witness.
   - In Theorem F's models, nothing is said about μ ≥ 𝔠.
   - B2 and Theorem W cover only Sierpiński graphs.
   - The window at κ = ℵ1 stays wide (§5).

## 7. What is not known

- **#1175 itself.** Neither a ZFC proof nor a model in which some uncountable κ has no witness is known.
  FC tags it `research open`.
- **The positive direction (ZFC).** Lemma R (trivial): if λ is a witness for κ, then every
  triangle-free graph with χ = λ has a subgraph with χ exactly κ (apply #1175 to a triangle-free host).
  So a ZFC proof needs two things:
  - **(G1) the "≥" problem:** some λ0 such that every G with χ(G) = λ0 has a triangle-free subgraph with
    χ ≥ κ.
    - This is the infinite form of the Erdős–Hajnal question that [EH85] call unsolved. [LHS20]
      Problem 5.9 is close to it.
    - By F3, no such λ0 is provably below 𝔠.
  - **(G2) triangle-free interpolation (Darboux) at some large gap.**
    - It is consistently false at (ℵ2, ℵ1) (Wang).
    - If the concurrent claim holds, it is consistently false at every (θ⁺, ℵ1) with θ regular.
  - No ZFC upper bound on the least witness is known for general graphs.
- **The negative direction at κ = ℵ1.** It needs one model in which every successor μ fails.
  - Komjáth 2002, Thm 3 (with Land), and Theorem F (¬CH) make all μ < 𝔠 fail, and nothing at or above
    𝔠.
  - The concurrent claim (GCH) makes every successor of a regular cardinal fail. If it holds, the
    successors of singular cardinals ≥ ℵ_{ω+1} remain. Its authors explain, in their §10, why one key
    lemma fails at a singular strong limit.
  - We do not know how to combine the two approaches: Theorem F needs a large continuum, and the
    concurrent construction uses GCH.
  - Our unrefereed heuristic: finite-condition methods like Theorem F's add reals, so they stop at the
    continuum.
- **Under V = L.**
  - Shelah's Thm 4.1 [Sh:347] gives exactly-θ-chromatic subgraphs of graphs on a regular λ all of whose
    initial segments have smaller chromatic number.
  - So in L a counterexample cannot be of that form.
  - Our notes sketch, unrefereed and with a gap at singular sizes, that in L #1175 at ℵ1 would follow
    from an exact-χ version of (G1). We claim nothing from this.
- **A K4-free version of Theorem F** for λ > ℵ1 was not attempted. It would make KS88 Thm 4 sharp in
  more models.
- **Sierpiński graphs.**
  - Theorem W for weakly inaccessible κ is open.
  - For well-orders of type larger than κ we have only a conjecture. *Conjecture WF2D (our notes):* if
    χ(S(w,r)) ≥ κ, then S(w,r) has a triangle-free subgraph of chromatic number exactly κ.
  - The obstruction left is a "staircase": κ many <_w-increasing κ-antichains whose cuts strictly
    decrease. A pure staircase has χ = 1, so any proof must use χ ≥ κ.
  - Non-induced subgraphs of Sierpiński's graph are not covered by §4.2.

## 8. Novelty (as far as we found)

**Sources searched.**
- erdosproblemaday.com: the #1175 page, /report/1175, and submissions 7mjpvq and rrzjvv. We also used
  the #739 pages and submissions searched for uepndq.
- [KS88] in full: the referee read it from Shelah's archive, and we read pp. 697 and 701–702.
- [EH78]: Defs. 0.1–0.6, p. 208, §2 up to Prop. 2.3, and §3 up to Lemma 3.4, read by us from the scan.
- [Ko11] in full.
- [Ko02], an author preprint, in full (read after publication, 1 Jan 2027; see the Update).
- [Sh:347]: §0 and §§3–5.
- Erdős–Hajnal 1968 (Tihany). Its Thm 6 uses density conditions of the form "every A of size α and B
  of size α⁺ span an edge".
- [EH85].
- [LHS20]. It has no generalisation of KS88 Thms 1–2 to graphs of size > ℵ1, and nothing on Sierpiński
  graphs.
- The abstract and zbMATH review of [Ko88].
- The abstracts of Komjáth–Shelah, "Finite subgraphs…" (arXiv math/0212064), and "On Taylor's problem"
  (arXiv math/9402213).
- Wang's draft.
- The README of the concurrent elcontemplador repository.
- FC `1175.lean`, `739.lean` and `740.lean`.
- 2024–2026 arXiv searches, which found only:
  - Sadhukhan 2308.14010 (finite shift graphs);
  - Soukup 1608.06981 (orientations);
  - Lambie-Hanson–Uhrik 2312.01828 (Hajnal–Máté graphs);
  - Nguyen–Walczak 2609.40192 (the finite Erdős–Hajnal girth problem).
- Web searches.

**Not read:**
- [Ko25]: we could not access the text, only the abstract and reference list;
- [Ko88] in full;
- Hajnal–Komjáth 1984 (Combinatorica 4);
- Galvin 1973.

These are among the likeliest places for a folklore remark.

**Per result:**
- **Lemma B.** New as far as found, with folklore-risk. It is a standard blow-up/density argument that
  strictly generalises the clique lemma. It is presented as a tool, not a headline result.
- **Corollary B2 and the answer to (c).** Correct, and new as an explicit statement as far as found, but
  **high folklore-risk**.
  - The key density claim is half of the EH78 p. 208 "well-known fact" (reals, ℵ1), and of EH78 Prop. 2.3
    (general κ, stronger hypothesis).
  - The rest is Lemma B and [ER60].
  - EH78 do not state anything about triangle-free subgraphs or chromatic number in the parts we read.
  - Neither [Ko11] nor [LHS20] mentions Sierpiński graphs.
  - We found no source that answers (c) or states the triangle-free conclusion.
- **Theorem W.** New as far as found. **Moderate folklore-risk for Case A** (the EH78 fact plus a
  blow-up), **low for Case B** (the cut and block analysis).
- **Theorem F.**
  - **λ = ℵ1: known** (KS88 Thm 1, with a larger subgraph class; also [Ko11] §3).
  - **General λ: new as far as found, high folklore-risk.** It is a straightforward extension of KS88
    Thms 1 and 3 that either author would likely regard as routine. None of [Ko02], [Ko11] and [LHS20]
    states it.
  - **The concurrent claim** (elcontemplador, GCH) is a different model and does not contain Theorem F.
    If it is correct, it supersedes Theorem F on the threshold side and at every successor of a regular
    cardinal.
  - Its #1175 consequences at κ = ℵ1 are **not new**. Komjáth 2002, Thm 3 [Ko02], with Land, already
    gives models with 𝔠 = λ⁺ in which every uncountable μ < 𝔠 fails, including limit and singular μ
    and successors of singular cardinals, and in a stronger form (no ℵ1-chromatic subgraph at all). So
    F2 is not new, nor are the #1175 parts of F1 and F4. The case μ = ℵ2 was known earlier (Komjáth
    1988), and μ = ℵ1 is ZFC (Land).
  - New for #1175, as far as found: F3 only.

That is a search, not a proof of priority.

## 9. Independent review

A separate Claude Opus 5.5 session refereed everything, blind. It was given the text under review and
public sources, not our status files or the finding sessions' reasoning. It wrote two reports, and all
its checks were by hand.

**Report 1: Lemma B, Corollary B2, Theorem W.**
- **What it read:** our notes on these results and on the reduction, the EPAD submission 7mjpvq, the
  EPAD #1175 page, the site's working report and rrzjvv.
- **Verdicts:**
  - Lemma B **HOLDS**: new as far as found, folklore-risk, present it as a tool.
  - Corollary B2 **HOLDS**, and the answer to (c) is "no" in ZFC. Folklore-risk **high**: the key
    claim is essentially in EH78, and no explicit statement of the triangle-free conclusion was found.
  - Theorem W **HOLDS**, with expository gaps: new as far as found, folklore-risk moderate for Case A
    and low for Case B.
- **Required fixes, all applied:**
  - credit EH78 for the key claim of B2, and use their name "Sierpiński graph";
  - in Theorem W (ii), justify "κ blocks ⇒ κ distinct cuts" through the κ^op order of the blocks met by
    Z (the statement is false for arbitrary families of blocks);
  - in (iv), say "upward closed in (B_c, <_r)";
  - in (i), state that b ↦ c is injective, which gives fewer than κ big blocks.
- The referee also noted that the "test cases" paragraph of our notes was asserted, not proved. It is
  left out here.

**Report 2: Theorem F.**
- **What it read:** the Theorem F text, our earlier paper (Theorem S⁺ and §§1–6), copies of the EPAD
  #1175 pages, and the full text of KS88.
- **Verdicts:**
  - Theorem F **HOLDS**: no mathematical gap, but five one-line justifications were missing.
  - Corollaries F1, F2, F4 **HOLD**.
  - Corollary F3 was **FIXABLE (wording)**: it stated a consistency result as if it were a ZFC lower
    bound.
  - Novelty: λ = ℵ1 is known (KS88 Thm 1). General λ is new as far as found, with high folklore-risk.
- **Required fixes, all applied:**
  - F3, and the summary line, rewritten as a consistency statement: no bound can be *provably* below
    𝔠;
  - KS88 Thms 1 and 3 credited as the source of the method, with λ = ℵ1 contained in KS88 Thm 1, μ = ℵ2
    covered by Komjáth 1988, and μ = ℵ1 ZFC (Land);
  - the five justifications added as (R1)–(R5): complete suborders, names, bookkeeping, new reals, and
    the hypothesis 2^λ = λ⁺;
  - the optional weakening of GCH to 2^λ = λ⁺, adopted.

**After the reports.**
- The fixes were applied from the reports' own wording. The text as written here was not reviewed
  again. That includes §5, the added sources ([Ko11], [Ko25], [Sh:347], [LHS20]) and the comparison with
  the concurrent claim.
- We then read the relevant pages of EH78 ourselves. They confirm the referee's reading of Def. 0.6,
  the p. 208 remark, Prop. 2.3 and Lemma 3.4.
- They also correct one detail: Prop. 2.3 is not credited to Hanf, whose theorem is used there only to
  produce suitable orders.
- We now say precisely that EH78 prove a partition relation, not a triangle-free or chromatic statement.

These are AI checks, not human ones.

## 10. How to check, and scope

**How to check.**
- **Lean (ZFC results):** run `lean/scripts/check.sh` after `lean/scripts/setup.sh`. It should end with `CHECK_LEAN: ALL PASS`.
- **Lemma B.** Three short bullets: triangles, the upper bound, and the lower bound through
  κ-completeness and χ(E) = κ.
- **Key claim of B2.** The two initial segments D, D′ and the κ^op construction. For the reals, the
  referee's transitivity cross-check.
- **Theorem W.** Case A; the reduction to κ-antichains; density in Case B1; and Case B2 (i)–(v),
  especially the added arguments in (i), (ii) and (iv).
- **Theorem F.** The four legality cases in Lemma C, the name count in (R3), and (R1)–(R5).
- **Small cases:**
  - r = w (A = K_κ) and r = the reverse of w (A empty) in Theorem W;
  - κ = ℵ1 with the first ℵ1 reals in §4.2;
  - λ = ℵ1 in Theorem F, against KS88 Thm 1.

**Scope.**
- Proved in ZFC: Lemma B, the key claim, Corollary B2, the answer to (c), and Theorem W.
- Proved as consistency results (relative to Con(ZFC)): Theorem F and Corollaries F1–F4.
- **Lean:** Lemma B, Corollary B2, the answer to (c) (every κ with ℵ0 < κ ≤ 𝔠, both graphs, every uncountable set of reals) and Theorem W are formalised in Lean 4 with Mathlib, in `lean/`. There is no `sorry`, `axiom` or `native_decide`. Every main theorem depends only on `propext`, `Classical.choice` and `Quot.sound`. `leanchecker` replays all 9 modules, and the statements copy FC's `chromaticCardinal` and `erdos_1175` byte for byte. Theorem F (forcing) is not formalised. See `lean/README.md`.
- No human has checked the proofs.
- Nothing here settles #1175.

## References

- [DM41] B. Dushnik, E. W. Miller, Partially ordered sets, Amer. J. Math. 63 (1941), 600–610. This is
  the source of κ → (κ, ω)², the Erdős–Dushnik–Miller theorem.
- [EH68] P. Erdős, A. Hajnal, On chromatic number of infinite graphs, in: Theory of Graphs (Tihany
  1966), Academic Press, 1968, 83–98.
- [EH78] P. Erdős, A. Hajnal, Embedding theorems for graphs establishing negative partition relations,
  Period. Math. Hungar. 9 (1978), 205–230. We used Def. 0.1, Defs. 0.3–0.6 (pp. 206–208), Prop. 2.3
  (p. 211) and Lemma 3.4 (p. 214).
- [EH85] P. Erdős, A. Hajnal, Chromatic number of finite and infinite graphs and hypergraphs, Discrete
  Math. 53 (1985), 281–285.
- [Elc26] elcontemplador (with OpenAI Codex), Chromatic gaps with a fixed countable bound, research
  draft, 31 Dec 2026, github.com/elcontemplador/erdos-1175-chromatic-gaps (README read; not checked by
  us).
- [ER60] P. Erdős, R. Rado, A construction of graphs without triangles having pre-assigned order and
  chromatic number, J. London Math. Soc. 35 (1960), 445–448.
- [Ko88] P. Komjáth, Consistency results on infinite graphs, Israel J. Math. 61 (1988), 285–294 (not
  read in full).
- [Ko02] P. Komjáth, Subgraph chromatic number, DIMACS Ser. Discrete Math. Theoret. Comput. Sci. 58
  (2002), 99–106 (read in an author preprint; see the Update).
- [Ko11] P. Komjáth, The chromatic number of infinite graphs — A survey, Discrete Math. 311 (2011),
  1448–1450, doi:10.1016/j.disc.2010.11.004.
- [Ko25] P. Komjáth, The Erdős–Hajnal problem list, Bull. Symbolic Logic 31 (2025), 418–461,
  doi:10.1017/bsl.2025.1 (text not read).
- [KS88] P. Komjáth, S. Shelah, Forcing constructions for uncountably chromatic graphs, J. Symbolic
  Logic 53 (1988), 696–707 [Sh:303].
- [LHS20] C. Lambie-Hanson, D. T. Soukup, Extremal triangle-free and odd-cycle-free colourings of
  uncountable graphs, arXiv:2002.02480 (2020).
- [Ra30] F. P. Ramsey, On a problem of formal logic, Proc. London Math. Soc. (2) 30 (1930), 264–286.
- [Sh:347] S. Shelah, Incompactness for chromatic numbers of graphs, in: A. Baker, B. Bollobás,
  A. Hajnal (eds.), A Tribute to Paul Erdős, Cambridge Univ. Press, 1990, 361–371.
- [Va99] Vázsonyi, Some of Paul's favourite problems (FC's source for the statement).
- Our earlier work: erdosproblemaday.com submission uepndq; DOI 10.5281/zenodo.25843110;
  github.com/NachoSEO/erdos-1175-shift-graphs.
- erdosproblemaday.com: /problem/1175, /report/1175, /submission/7mjpvq, /submission/rrzjvv,
  /submission/eeam0i, and the #739 write-up of 28 Dec 2026.
- R. Wang, Hatsuyuki-Ruth/relative-consistency, commit c13de41 (erdos-739-gch), and the draft "Chromatic
  gaps at double successors under GCH".
- Formal Conjectures: `FormalConjectures/ErdosProblems/1175.lean`, `739.lean`, `740.lean`.

## Authorship and AI disclosure

- Nacho Mascort directed this work.
- Lemma B, Corollary B2 and Theorem W were found by Claude Opus 5.5 (Anthropic), in Claude Code. The
  same model searched the literature.
- Theorem F was found by a separate session running Claude Fable 5.2 (Anthropic). That session had not
  read KS88. It expected its proof to be the KS88 method, and the referee confirmed this from the paper.
- A separate blind Claude Opus 5.5 session refereed everything (§9).
- This text was written by Claude Opus 5.5 from the working notes and the two referee reports.
- The Update of 1 Jan 2027, and the corrections crediting [Ko02], follow a separate blind Claude check of
  [Ko02] against this text.
- No human has checked the mathematics.

## License

- **Text** (this README): CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. Copyright (c) 2026
  Nacho Mascort.
- **Code:** there is no code in this package. Any code added later is under the MIT License; see
  [`LICENSE`](LICENSE).
- **Formal Conjectures excerpt** (the quoted `erdos_1175` statement): Copyright 2026 The Formal
  Conjectures Authors, Apache License 2.0.
