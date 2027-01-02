# Erdős Problem #1175, partial result: shift graphs have triangle-free subgraphs of every regular uncountable chromatic number (ZFC)

**Claim: partial. This does NOT settle #1175.**

**Main result (Theorem S).** In ZFC, and self-contained, every shift graph Sh_2(μ) with μ large enough
has a triangle-free subgraph of chromatic number exactly κ, for every regular uncountable κ. "Large
enough" means μ ≥ ν⁺ for some ν ≥ κ^{<κ} with cf ν = κ.

**Strengthening (Theorem S⁺).** It replaces the elementary colouring by two classical ZFC colourings:
Todorcevic's for successors of regular cardinals and Shelah's for successors of singular cardinals.
This lowers the threshold to μ ≥ (κ^{<κ})⁺. Its Corollary (§3.4) reads: **for regular uncountable κ,
every shift graph of chromatic number > κ has a triangle-free subgraph of chromatic number exactly κ.**
Corollary′ (§3.4′, added 31 Dec 2026, after submission) extends this to **every** uncountable κ,
singular ones included.

Consequences:
- shift graphs, and every graph that contains a large enough shift graph as a subgraph, cannot be
  counterexamples to #1175;
- the "triangle-free chromatic interpolation" step, to which erdosproblemaday.com's working report
  reduces the exact-κ case, holds for shift graphs.

## 1. Statement worked on

Formal Conjectures, `FormalConjectures/ErdosProblems/1175.lean`, main statement. It is tagged
`research open`, and the file on `main` was unchanged on 31 Dec 2026.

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

Two variants:
- `threshold_formulation` asks the same for every graph with χ ≥ λ. It is a strengthening.
- `aleph_one` (κ = λ = ℵ1) fails in ZFC by Land's construction (§2). FC still tags it `research open`.

Everything proved below concerns the class of shift graphs. The problem itself stays open.

## 2. Prior work

**Komjáth–Shelah [KS88]** (FC's reference):
- Thm 1: consistently with 2^ℵ0 = ℵ2, there is a graph of chromatic number ℵ1 in which every
  K(ω+1)-free subgraph, in particular every triangle-free subgraph, is countably chromatic.
- Thm 4: a K4-free graph with χ > 2^ℵ0 has an uncountably chromatic triangle-free subgraph.

**J. Land (2026, for #740).** FC `740.lean` records #740 as solved, with a Lean proof in the Palomar
registry. Land gives, in ZFC, a graph of chromatic number ℵ1 whose triangle-free subgraphs are all
countably chromatic, so λ = κ = ℵ1 fails in ZFC.

**Juan Beltran**, erdosproblemaday.com submission
[7mjpvq](https://erdosproblemaday.com/submission/7mjpvq) (27 Dec 2026, VERIFIED by the site, with Lean).
Land's construction works for every successor κ = θ⁺:
- no λ ≤ κ works;
- if some λ works, the least such λ is a successor ≥ κ⁺.

**erdosproblemaday.com working report** [/report/1175](https://erdosproblemaday.com/report/1175)
(28 Jul 2026):
- the K_q-free hierarchy: if G is K_q-free and all its triangle-free subgraphs have χ ≤ κ, then
  χ(G) ≤ ℶ_{q−3}(κ);
- the clique lemma: a graph containing K_κ has an exactly κ-chromatic triangle-free subgraph, by the
  Erdős–Rado graph [ER60];
- on finite-clique hosts, a reduction of the exact-κ case to **triangle-free interpolation at κ**:
  "every triangle-free graph of chromatic number > κ has a subgraph of chromatic number exactly κ".
  The report marks this step [c], not proved.

**DotCSV**, submission [rrzjvv](https://erdosproblemaday.com/submission/rrzjvv) (18 Dec 2026; site
verdict PARTIAL). Positive consistency:
- from an inaccessible limit of measurables, a model of ZFC + CH in which every graph X with
  χ(X) > 2^{<κ} has a spanning subgraph of chromatic number κ with a homomorphism to any prescribed
  graph of size and chromatic number κ;
- so #1175 holds in that model, even with large odd girth;
- the site checked the one-stage engine (one measurable, CH, the pair (ℵ2, ℵ1)), not the iteration.

**Daniel Seijo**, submission [eeam0i](https://erdosproblemaday.com/submission/eeam0i) for #739
(VERIFIED by the site, 27 Dec 2026):
- consistently with CH and 2^ℵ1 = ℵ3, some graph of size and chromatic number ℵ2 has no subgraph of
  chromatic number ℵ1;
- in that model λ = ℵ2 does not work for κ = ℵ1, so DotCSV's threshold χ > 2^{<κ} is not a ZFC theorem.

**Ruth Wang**,
[Hatsuyuki-Ruth/relative-consistency](https://github.com/Hatsuyuki-Ruth/relative-consistency/tree/c13de4111047c68b98cbfe97a5f552a29810239d/erdos-739-gch)
at c13de41: a Lean proof, prepared with GPT-6.3 Astra.
- erdosproblemaday.com's #739 write-up (28 Dec 2026) describes it and reports rebuilding it.
- It shows: if ZFC is consistent, so is ZFC + GCH + "some triangle-free graph on ω2 has chromatic number
  ℵ2, and none of its subgraphs has chromatic number ℵ1".
- So triangle-free interpolation at ℵ1 is consistently false, even under GCH.
- We have not read this proof.

**Galvin's question (#739)** [Ga73]:
- Galvin showed that the induced version implies 2^k < 2^n for all k < n. The argument uses shift
  graphs; see Remark (i).
- Komjáth [Ko88b]: consistently with 2^ℵ0 = 2^ℵ1 = 2^ℵ2 = ℵ3, some ℵ2-chromatic graph has no
  ℵ1-chromatic subgraph.
- Javi Lopez (submission 96a4h8, VERIFIED; site write-up 28 Dec 2026): from a huge cardinal, a model of
  GCH in which Galvin's statement holds for all graphs.

**Classical tools used here:**
- shift graphs and their chromatic number (Erdős–Hajnal [EH68]);
- the line-digraph formula (§3.0); the finite case is Harner–Entringer [HE72] and Poljak–Rödl [PR81];
- the Erdős–Hajnal–Rado colouring [EHR65], which is Claim 1 below;
- two ZFC colourings, used only in Theorem S⁺:
  - Todorcevic's λ⁺ ↛ [λ⁺]²_{λ⁺} for regular λ [Tod87];
  - Shelah's Pr₁(λ⁺, λ⁺, cf λ, cf λ) for singular λ [Sh:g, Ch. II].

## 3. Results (all in ZFC)

**Notation.**
- Sh_2(μ) has as vertices the pairs (α,β) with α < β < μ, and as edges the pairs {(α,β),(β,γ)} with
  α < β < γ. It is triangle-free.
- For an acyclic digraph D, L(D) is the graph on the arcs of D in which consecutive arcs u→v, v→w are
  adjacent.
- If D has no directed cycle of length ≤ 3, then L(D) is triangle-free.
- Sh_2(μ) = L(transitive tournament on μ).
- χ(D) is the chromatic number of the underlying graph of D.

### 3.0 Recalled: the chromatic number of a line digraph (infinite case)

For every **infinite** cardinal ν: χ(L(D)) ≤ ν if and only if χ(D) ≤ 2^ν. Hence:
- if χ(D) is infinite, then χ(L(D)) = min{ν : χ(D) ≤ 2^ν};
- for infinite μ, χ(Sh_2(μ)) = min{ν : μ ≤ 2^ν}; in particular χ(Sh_2(μ)) > κ iff μ > 2^κ.

For finite values the formula is different (Harner–Entringer; Poljak–Rödl, with the middle binomial
coefficient). Only infinite ν ≥ κ > ℵ0 is used below.

Proofs:
- **≤.** Let g: V(D) → ^ν2 be a proper colouring. Colour the arc u→v by (Δ(g(u),g(v)), g(u)(Δ)), where
  Δ is the first place where the two sequences differ. Suppose two consecutive arcs u→v and v→w got the
  same colour (δ,i). Then g(v)(δ) = 1−i (from u→v) and g(v)(δ) = i (from v→w), a contradiction. This uses
  ν·2 colours, which equals ν because ν is infinite.
- **≥** (valid for every ν). Given a proper ν-colouring c of L(D), the map u ↦ {c(u→w) : u→w} is a
  proper colouring of D. Suppose u→v and the two sets were equal. Then c(u→v) = c(v→w) for some w, and
  u→v, v→w is an edge of L(D), a contradiction.
- **The formula.** If χ(D) is infinite, χ(L(D)) cannot be a finite n, since that would give
  χ(D) ≤ 2^n. So both sides equal the least infinite ν with χ(D) ≤ 2^ν. For Sh_2(μ), the transitive
  tournament on μ has χ = μ.

### 3.1 Theorem S (main result). Shift graphs contain triangle-free subgraphs of every regular uncountable chromatic number

**Theorem S.** Let κ be regular and uncountable, τ = κ^{<κ}, and ν a cardinal ≥ τ with cf ν = κ (for
example ν = τ^{+κ}). For every μ ≥ ν⁺, Sh_2(μ) has a (triangle-free) subgraph H with χ(H) = κ.

*Proof.* Since Sh_2(ν⁺) is an induced subgraph of Sh_2(μ), we may take μ = ν⁺.
- Fix ⟨ν_i : i < κ⟩ increasing and cofinal in ν. Let π: ν → κ, π(γ) = min{i : γ < ν_i}. Each fibre
  π^{-1}(i) ⊆ ν_i has size < ν.
- For each β < ν⁺ fix an injection e_β: β → ν.
- Define c: [ν⁺]^2 → κ by c(α,β) = π(e_β(α)) for α < β.

*Claim 1. If X ⊆ ν⁺ and |X| = ν⁺, then |c″[X]^2| = κ.*
- Let β be the ν-th element of X, so |X∩β| = ν, and put Z = e_β[X∩β], a set of size ν.
- Suppose Z met fewer than κ fibres, say those indexed by I with |I| < κ. Since κ = cf κ, I is bounded
  by some j < κ, so Z ⊆ ν_j and |Z| < ν, a contradiction.
- So the values c(α,β), α ∈ X∩β, are κ many.

*The graph.* H has vertex set [ν⁺]^2 and edges {(α,β),(β,γ)} with α < β < γ and c(α,β) ≠ c(β,γ).
H ⊆ Sh_2(ν⁺), so H is triangle-free, and c properly colours H, so χ(H) ≤ κ.

*Claim 2. χ(H) ≥ κ.*
- Let d: [ν⁺]^2 → θ properly colour H, with θ < κ.
- For β < ν⁺ and k < θ, let In_β^k = {α < β : d(α,β) = k} and Out_β^k = {γ > β : d(β,γ) = k}.
- If both are nonempty, take α ∈ In_β^k and γ ∈ Out_β^k. The vertices (α,β) and (β,γ) are
  Sh_2-adjacent with the same d-colour, hence not H-adjacent, hence c(α,β) = c(β,γ). So all arcs at β
  with d-colour k carry one c-value, ξ_β(k).
- Let the *pattern* P_β: θ → {0,1,2,3} × (κ ∪ {∗}) record which of In_β^k and Out_β^k are nonempty, and
  ξ_β(k) when both are (∗ otherwise). There are at most (4κ)^θ ≤ τ < ν⁺ patterns.
- Since ν⁺ is regular, some pattern class X = {β : P_β = P} has size ν⁺.
- Take α < β in X and let k = d(α,β). Then β ∈ Out_α^k and α ∈ In_β^k. Since P_α = P_β = P, the k-th
  entry of P says both sides are nonempty, and c(α,β) = ξ_α(k) is the value stored in P(k).
- Hence c″[X]^2 ⊆ {ξ : some P(k) = (both, ξ)}, a set of size ≤ θ < κ. This contradicts Claim 1. ∎

Where the hypotheses are used:
- regularity of κ: only in Claim 1;
- cf ν = κ: only in Claim 1;
- κ^{<κ} ≤ ν: only to count patterns; κ^θ ≤ κ^{<κ} for θ < κ, and κ^θ = κ if θ is finite;
- regularity of ν⁺, and the choice of the injections e_β: AC.

Neither GCH nor any assumption on 2^{<κ} is used.

### 3.2 Theorem S′ (line digraphs)

**Theorem S′.** Let κ be regular and uncountable, and ν ≥ κ^{<κ} with cf ν = κ. Let D be a digraph
whose arcs all point upward along a well-order of V(D), and in which every vertex has at most ν
back-neighbours. If χ(D) = ν⁺, then L(D) has a triangle-free subgraph with χ = κ.

Theorem S is the case where D is the transitive tournament on ν⁺. An earlier draft also stated a case
κ^{<κ} < χ(D) ≤ 2^κ. The referee pointed out that it is trivial: by §3.0, χ(L(D)) = κ already there.
It is dropped.

*Proof.*
- **The colouring.**
  - L(D) is triangle-free, since D has no directed cycles.
  - Take π: ν → κ as in Theorem S and injections e_v: N^−(v) → ν.
  - Put c(u→v) = π(e_v(u)), and let H_c be the subgraph of L(D) whose edges are the consecutive pairs
    u→v, v→w with c(u→v) ≠ c(v→w). Then χ(H_c) ≤ κ.
- **Setting up the contradiction.**
  - Let d properly colour H_c with θ < κ colours.
  - Define In_v^k, Out_v^k, ξ_v(k) and the patterns P_v at the vertices of D exactly as in Claim 2. As
    there, all arcs at v with d-colour k carry the c-value ξ_v(k) when In_v^k and Out_v^k are both
    nonempty.
  - There are at most κ^θ ≤ κ^{<κ} ≤ ν pattern classes Y_P ⊆ V(D).
- **A large class.**
  - If every D[Y_P] had χ ≤ ν, then χ(D) ≤ ν·ν = ν. So some Y = Y_P has χ(D[Y]) > ν.
  - Then some v ∈ Y has a set B of ν back-neighbours inside Y. Otherwise colour Y greedily along the
    well-order: each vertex has fewer than ν earlier neighbours in Y, so a colour < ν is always free.
    That would give χ(D[Y]) ≤ ν.
- **The contradiction.**
  - For u ∈ B let k = d(u→v). Then Out_u^k ∋ v and In_v^k ∋ u, and P_u = P_v = P.
  - So P(k) has both flags set, and c(u→v) = ξ_v(k) lies in C_P = {ξ : some P(k) = (both, ξ)}, which
    has size ≤ θ.
  - But e_v[B] has size ν, so, as in Claim 1, it meets κ fibres of π. So {c(u→v) : u ∈ B} has size κ > θ,
    a contradiction. ∎

### 3.3 Theorem S⁺ (classical colourings in place of Claim 1)

Claim 2 needs only this: for some ρ ≥ κ^{<κ}, a colouring c: [ρ⁺]² → κ with |c″[X]²| = κ for every
X ∈ [ρ⁺]^{ρ⁺}. Two ZFC theorems supply one.

**Cited theorem A (Todorcevic [Tod87]).** For every infinite regular cardinal ρ, ρ⁺ ↛ [ρ⁺]²_{ρ⁺}.
That is, there is f: [ρ⁺]² → ρ⁺ with f″[A]² = ρ⁺ for every A ⊆ ρ⁺ of size ρ⁺.

- **Where it is proved.** [Tod87, §5 "Coloring larger squares", (5.1)–(5.2)].
  - Assumption (5.1): θ = ρ⁺ with ρ regular, and a C-sequence ⟨C_α : α < ρ⁺⟩ with otp C_α ≤ ρ. Such
    a sequence exists in ZFC: take C_α club in α of order type cf α ≤ ρ.
  - Under (5.1) Todorcevic defines a: [ρ⁺]² → ρ⁺ and proves (5.2): for every A ⊆ ρ⁺ of size ρ⁺,
    a″[A]² contains a club relative to S = {δ < ρ⁺ : cf δ = ρ}.
- **The Solovay splitting step.** S is stationary in ρ⁺.
  - By Solovay's theorem (see Jech, *Set Theory*, 3rd ed., Ch. 8), S splits into ρ⁺ pairwise disjoint
    stationary sets ⟨S_i : i < ρ⁺⟩.
  - Put f(α,β) = i if a(α,β) ∈ S_i, and f(α,β) = 0 if a(α,β) ∉ S.
  - For A of size ρ⁺, a″[A]² ⊇ C ∩ S for some club C, and C meets every S_i, so f″[A]² = ρ⁺.
  - Todorcevic describes the same step himself in §4, for ω1.
- **Checking.** The second blind referee (§8) checked (5.1)–(5.2) against the text of the paper,
  through the OCR layer of the scanned PDF.
- **Secondary statements.** Rinot [Ri11, §1]: "at the mid 1980's, Todorcevic [16] (= [Tod87]) made a
  breakthrough, proving outright in ZFC that λ⁺ ↛ [λ⁺]²_{λ⁺} holds for every regular cardinal λ".
  There "the (negative) partition relation κ ↛ [κ]²_θ stands for the existence of a function
  f: [κ]² → θ such that f″[A]² = θ for every A ⊆ κ of size κ".
- **The rectangular form.** λ⁺ ↛ [λ⁺; λ⁺]²_{λ⁺} is stronger.
  - Rinot–Todorcevic [RT13] give a uniform proof of it for every regular λ.
  - Earlier cases are due to Shelah, for uncountable λ (e.g. [Sh:572]), and to Moore [Mo06], for
    λ = ℵ0.
  - Poór–Rinot [PR23] use [RT13] for every infinite regular λ.

**Cited theorem B (Shelah [Sh:g, Ch. II = Sh:355, Conclusion 4.1(a), p. 67]).** For every singular
cardinal ρ, Pr₁(ρ⁺, ρ⁺, cf ρ, cf ρ) holds.

- **Definition.** Pr₁(λ, λ, θ, σ) asserts a colouring c: [λ]² → θ with the following property. For
  every family of λ pairwise disjoint sets t_α ∈ [λ]^{<σ} and every ς < θ, there are α < β with c
  constant equal to ς on t_α × t_β.
- **Consequence.** Take the t_α to be singletons (allowed since σ = cf ρ > 2). This gives
  ρ⁺ ↛ [ρ⁺]²_{cf ρ}: some f: [ρ⁺]² → cf ρ takes all cf ρ values on every X ⊆ ρ⁺ of size ρ⁺.
- **Sources.** We state the theorem as Eisworth states it, in [Ei07] and [Ei10]. We did not read
  Shelah's book itself.
  - [Ei07]: the scale colouring "witnesses that Pr₁(μ⁺,μ⁺,cf(μ),cf(μ)) holds for any singular μ ---
    this is a result of Shelah (Conclusion 4.1(a) on page 67 of [Sh:355])".
  - [Ei10]: (1.1) states the same. After the definition of Pr₁ it notes that for θ > 2,
    Pr₁(λ,μ,κ,θ) implies λ ↛ [μ]²_κ, "as one may take the sets t_α to be singletons".

**Lemma.** For every regular κ, cf(κ^{<κ}) ≥ κ.

*Proof.* Let τ = κ^{<κ} = sup{κ^θ : θ < κ a cardinal}.
- **The supremum is attained, τ = κ^{θ0}.** Then for every θ < κ, τ^θ = κ^{θ0·θ} ≤ τ. Here
  θ0·θ = max(θ0, θ) < κ, or θ0·θ is finite and κ^{θ0·θ} = κ. So τ^θ = τ for all θ < κ. By König,
  τ^{cf τ} > τ, so cf τ ≥ κ.
- **The supremum is not attained.** Then κ is a limit cardinal, and θ ↦ κ^θ is nondecreasing and not
  eventually constant on the κ cardinals below κ. So cf τ = cf κ = κ. ∎

**Theorem S⁺.** Let κ be regular and uncountable, τ = κ^{<κ}, and ρ ≥ τ a cardinal with cf ρ ≥ κ.
For every μ ≥ ρ⁺, Sh_2(μ) has a triangle-free subgraph H with χ(H) = κ. By the Lemma, ρ = τ
qualifies, so this holds for **every μ ≥ (κ^{<κ})⁺**.

*Proof.* As before we may take μ = ρ⁺.
- **A colouring that is onto on large sets.**
  - If ρ is regular, take f: [ρ⁺]² → σ := ρ⁺ from Theorem A.
  - If ρ is singular, take f: [ρ⁺]² → σ := cf ρ from Theorem B.
  - In both cases f″[A]² = σ for every A ∈ [ρ⁺]^{ρ⁺}, and σ ≥ κ.
- Fix a surjection s: σ → κ and put c = s∘f: [ρ⁺]² → κ.
- *Claim 1⁺.* For every X ∈ [ρ⁺]^{ρ⁺}, c″[X]² = s[f″[X]²] = s[σ] = κ.
- Define H from c exactly as in Theorem S, with ν⁺ replaced by ρ⁺. Then H ⊆ Sh_2(ρ⁺) is triangle-free,
  and c is a proper κ-colouring of H.
- **Claim 2 goes through word for word.**
  - A proper d with θ < κ colours gives at most κ^θ ≤ τ ≤ ρ < ρ⁺ patterns.
  - ρ⁺ is regular, so some pattern class X has size ρ⁺.
  - Then c″[X]² has size ≤ θ < κ, contradicting Claim 1⁺. ∎

Regularity of ρ is used only to choose between Theorems A and B. Claim 2 uses only that ρ⁺ is regular.

**S⁺ contains Theorem S.** In Theorem S, ν ≥ τ, so ν⁺ ≥ τ⁺. Theorem S stays the main result because
it is self-contained: it needs only the Erdős–Hajnal–Rado colouring, proved inline. S⁺ rests on the
two cited theorems.

### 3.4 Corollary (interpolation for shift graphs; uses S⁺)

**Corollary.** Let κ be regular and uncountable. Every shift graph of chromatic number > κ has a
triangle-free subgraph of chromatic number exactly κ. That is, for every μ > 2^κ, Sh_2(μ) has a
triangle-free subgraph H with χ(H) = κ. This is ZFC, using the cited Theorems A and B.

*Proof.* By §3.0, χ(Sh_2(μ)) > κ iff μ > 2^κ. Put τ = κ^{<κ} ≤ κ^κ = 2^κ < μ, so μ ≥ τ⁺. By the
Lemma cf τ ≥ κ, so S⁺ applies with ρ = τ. ∎

**When 2^{<κ} < 2^κ the Corollary is immediate** (pointed out by the EPAD review of uepndq). Put
μ′ = (2^{<κ})⁺. Then μ′ ≤ 2^κ < μ. Also 2^ν ≤ 2^{<κ} < μ′ for every cardinal ν < κ. So by §3.0,
χ(Sh_2(μ′)) = κ. Sh_2(μ′) is an induced subgraph of Sh_2(μ), and every shift graph is triangle-free.
This holds, for example, under GCH. So the content of the Corollary is the case 2^{<κ} = 2^κ, where
no shift graph of chromatic number exactly κ is available and S⁺ is needed.

**The case excluded in the first version.** That version excluded μ = (2^κ)⁺ with τ = 2^κ singular.
- There cf(2^κ) > κ by König, so Theorem B applies to ρ = 2^κ.
- Theorem S cannot be used there, since it needs cf ν = κ.
- The case is not vacuous. By Easton's theorem, 2^ℵ0 = 2^ℵ1 = ℵ_{ω2} is consistent, and then for
  κ = ℵ1, τ = 2^κ = ℵ_{ω2} is singular.

### 3.4′ Corollary′ (every uncountable κ; added 31 Dec 2026, after submission uepndq)

**Corollary′.** Let κ be any uncountable cardinal, regular or singular, and μ any cardinal. Then Sh_2(μ)
has a triangle-free subgraph of chromatic number exactly κ **if and only if** χ(Sh_2(μ)) ≥ κ. In
particular, for every uncountable κ, every shift graph of chromatic number > κ has a triangle-free
subgraph of chromatic number exactly κ. This is ZFC, using the cited Theorems A and B through the
Corollary.

*Proof.* "Only if": a subgraph has chromatic number at most χ(Sh_2(μ)). "If": shift graphs are
triangle-free, so if χ(Sh_2(μ)) = κ take H = Sh_2(μ). If χ(Sh_2(μ)) > κ and κ is regular, this is the
Corollary. Let κ be singular and χ(Sh_2(μ)) ≥ κ. Choose uncountable successor cardinals κ_j < κ
(j < cf κ) cofinal in κ; each κ_j is regular. Since κ_j < χ(Sh_2(μ)), §3.0 gives μ > 2^{κ_j}. As
cf κ < μ, split μ into cf κ pairwise disjoint sets A_j of size μ. Sh_2(A_j) is a subgraph of Sh_2(μ)
isomorphic to Sh_2(μ), so by the Corollary at κ_j it has a triangle-free subgraph H_j with
χ(H_j) = κ_j. The vertex sets [A_j]² are pairwise disjoint, so H = ⋃_j H_j is a disjoint union of
triangle-free graphs. Colouring each H_j with colours from κ_j ⊆ κ gives χ(H) ≤ κ, and
χ(H) ≥ χ(H_j) = κ_j for every j gives χ(H) ≥ sup_j κ_j = κ. ∎

The disjoint-union step is the standard one; all the content is in the regular case. This route was
suggested by a blind Claude referee. While formalizing S⁺ in Lean we had first noticed that its proof
never uses the regularity of κ (`theorem_S_plus_of_not_regular` in `lean/`, from Theorem A with
ρ = (κ^{<κ})⁺, so for μ ≥ (κ^{<κ})⁺⁺); the referee confirmed that and pointed out that Corollary′ is
sharper. Corollary′ itself is not formalized.

### 3.5 Remarks

- **(i)** Take κ = ℵ1 and assume 2^ℵ0 = 2^ℵ1.
  - No induced subgraph of any shift graph has chromatic number ℵ1. This is Galvin's obstruction, and
    here it follows from §3.0: an induced subgraph of Sh_2(μ) on W ⊆ [μ]² is L(D) for the digraph
    D = (μ, W). So χ = ℵ1 would need 2^ℵ0 < χ(D) ≤ 2^ℵ1.
  - Every subgraph of a shift graph with ≤ ℵ1 vertices is countably chromatic. Its vertices use a set S
    of at most ℵ1 ordinals, so it lies inside L(T_S) for the transitive tournament T_S on S, and
    χ(L(T_S)) ≤ ℵ0 by §3.0 because |S| ≤ ℵ1 ≤ 2^ℵ0.
  - So the H of Theorem S is non-induced, and it reaches χ = ℵ1 only "globally".
- **(ii)** Consequence for #1175. Every graph that contains Sh_2(((κ^{<κ})^{+κ})⁺) as a subgraph
  satisfies the conclusion of #1175 for κ; with S⁺, already Sh_2((κ^{<κ})⁺) suffices. So the natural
  Galvin-type counterexample family, shift graphs under 2^{<κ} = 2^κ, cannot refute #1175 or its
  threshold variant.
- **(iii)** Consequence for #739 (Galvin's question), corrected after review.
  - **Theorem S** gives ZFC instances of Galvin's property for shift graphs (subgraphs, not induced).
  - **The Corollary** gives the property for every shift graph and every regular uncountable κ below
    its chromatic number.
  - **Galvin's own example.** Sh_2((2^ℵ0)⁺) has χ = ℵ2 and no induced ℵ1-chromatic subgraph under
    2^ℵ0 = 2^ℵ1 < 2^ℵ2. In ZFC it has a non-induced triangle-free subgraph of chromatic number ℵ1.
  - **Theorem S alone does not reach that graph.** For κ = ℵ1 we have τ = 2^ℵ0, and
    cf(2^ℵ0) = cf(2^ℵ1) > ℵ1 by König. So ν = 2^ℵ0 is not admissible, the least admissible ν is
    (2^ℵ0)^{+ω1}, and the threshold ((2^ℵ0)^{+ω1})⁺ lies above that graph.
  - **S⁺ with ρ = 2^ℵ0 covers it**, since cf ρ ≥ ℵ1 = κ by König: through Theorem A when 2^ℵ0 is
    regular, and through Theorem B when it is singular.

  This says nothing about #739 for general graphs.

## 4. Exact relevance to #1175

Write ν for any cardinal as in Theorem S, for example ν = (κ^{<κ})^{+κ}.

1. **Graphs containing a large shift graph.** Every graph G containing Sh_2(ν⁺) as a subgraph, not
   necessarily induced, has a triangle-free subgraph of chromatic number exactly κ. By S⁺, Sh_2((κ^{<κ})⁺)
   already suffices. So no such G can witness a failure of #1175 at κ.
2. **Shift graphs are not counterexamples.** If χ(Sh_2(μ)) = λ > ν, then μ > 2^ν ≥ ν⁺ by §3.0, so (1)
   applies. Hence, for every λ > ν, every shift graph of chromatic number λ has a triangle-free subgraph
   of chromatic number κ, and the shift-graph family cannot refute #1175 at any regular uncountable κ.
   With S⁺ (the Corollary) it holds for every λ > κ, with no exception. By Corollary′ (§3.4′) the same holds for every
   uncountable κ, regular or singular.
3. **The site's step [c] for shift graphs.** Triangle-free interpolation at κ (the step [c] of
   /report/1175) holds in ZFC when the triangle-free graph is a shift graph Sh_2(μ):
   - for all μ ≥ ν⁺, by Theorem S;
   - for all μ > 2^κ, that is, for every shift graph of chromatic number > κ, by the Corollary.

   In general it is consistently false (Wang's GCH graph, §2).
4. **What this does NOT do.** It does not settle #1175 in either direction. It gives no λ that works
   for all graphs, and it constructs no model in which some κ has no λ. The site's reduction applies
   [c] to an arbitrary triangle-free subgraph H of a finite-clique host. Our results say nothing about
   such an H unless it contains a large shift graph.

## 5. What is not known

- **#1175 itself.** Neither a ZFC proof nor a model in which some uncountable κ has no witness λ is
  known. Positive consistency: DotCSV. Known failures: in ZFC only for λ ≤ κ with κ a successor (Land,
  Beltran); in particular models for particular λ (Komjáth–Shelah, Seijo, Wang).
- **Triangle-free interpolation in general.** It is consistently false at ℵ1, even with GCH (Wang). We
  do not know whether it can be proved for triangle-free graphs of sufficiently large chromatic number,
  which is what #1175 would need.
- **Shift graphs, remaining cases.**
  - Singular κ: covered by Corollary′ (§3.4′, added 31 Dec 2026), for every shift graph of chromatic
    number ≥ κ.
  - Subgraphs of shift graphs that contain no large Sh_2 are not covered.
- **Other candidate counterexamples** are not addressed by this note: Land-type tree graphs, the
  Komjáth–Shelah forcing graphs, Wang's graph.
- **Folklore.** Whether Theorem S is folklore is not known (§7).

## 6. How to check

There is no code: the result is a ZFC proof.
- **Theorem S (§3.1)** is about 40 lines. Check, in order:
  1. H ⊆ Sh_2(ν⁺), so H is triangle-free.
  2. c is a proper κ-colouring of H, by the definition of H.
  3. Claim 1: the ν-th element β of X exists, |X∩β| = ν, and regularity of κ bounds any set of fewer
     than κ fibres.
  4. Claim 2: the common c-value ξ_β(k), the pattern count κ^θ ≤ κ^{<κ}, regularity of ν⁺, and the step
     "both flags are set at α, so c(α,β) = ξ_α(k)".
- **Theorem S⁺ (§3.3)** changes only Claim 1. It is replaced by a cited colouring, composed with a
  surjection onto κ: Theorem A for regular ρ, Theorem B for singular ρ.
- **Lemma and Corollary (§3.3–3.4)**: König's theorem plus §3.0.
- **Small cases to try:**
  - κ = ℵ1 under GCH: Sh_2(ℵ3) has χ = ℵ2 and, by Theorem S with ν = ℵ1, an ℵ1-chromatic
    triangle-free subgraph;
  - κ = ℵ1 under 2^ℵ0 = 2^ℵ1 = ℵ3: τ = ℵ3 is regular, so Sh_2(μ) for every μ ≥ ℵ4 has one
    (Theorem A);
  - κ = ℵ1 under 2^ℵ0 = 2^ℵ1 = ℵ_{ω2} (Easton): τ = ℵ_{ω2} has cofinality ω2. Galvin's graph
    Sh_2(ℵ_{ω2+1}), with χ = ℵ2, has one through Theorem B.

## 7. Novelty

**We found no earlier statement of Theorem S, S′, S⁺ or the Corollary.** Searched (30–31 Dec 2026):
- erdosproblemaday.com:
  - #1175: the problem page, /report/1175, and submissions 7mjpvq and rrzjvv;
  - #739: the problem page, the 28 Dec write-up, and submissions eeam0i, al03pb and 96a4h8.
- FC `1175.lean`, `739.lean`, `740.lean`, `918.lean`, `919.lean`, `1176.lean`, and FC and teorth pull
  requests mentioning 1175.
- Komjáth–Shelah 1988: the scanned paper via shelah.logic.at, pages 697 and 701–702.
- Lambie-Hanson–Rinot (arXiv 1708.06929), LaTeX source: its tables of compactness and incompactness
  results.
- LaTeX sources of Rinot (arXiv 1103.2838), Poór–Rinot (arXiv 2305.11155) and Eisworth (arXiv
  math/0703647, 0905.3754); the OCR text of [Tod87] §5.
- GitHub repository and code search: "erdos_1175", "erdos 1175", "shift graph" together with
  chromatic and Galvin, Todorcevic together with 1175.
  - tanoy2k/erdos-1175-lean4-bounds: 44 modules, none about shift graphs.
  - Mandrilsquad1441/erdos-resultados/erdos1175: last commit 27 Dec.
  - plasma-ai/erdos: its #1175 page, and its summary of Komjáth's 2025 problem list, whose Problem 45(A)
    commentary mentions only Komjáth–Shelah.

The first blind referee (§8) also searched:
- zbMATH reviews of Galvin 1973, Komjáth 1988, Komjáth 2002 and Shelah 1990;
- abstracts of Komjáth–Shelah 1988, Lambie-Hanson–Soukup (arXiv 2002.02480) and the Baumgartner memorial
  (arXiv 1705.02219);
- the arXiv API.

**Honest assessment.**
- The ingredients are classical: shift graphs, the line-digraph formula, the Erdős–Hajnal–Rado,
  Todorcevic and Shelah colourings, and a pigeonhole on patterns.
- The theorem may well be folklore.
- We could not read in full the most likely places for such a remark:
  - Galvin 1973 and Komjáth's surveys: paywalled, or the host was unreachable;
  - Komjáth's 2025 Erdős–Hajnal problem list (Bull. Symb. Logic 31): read only through plasma-ai's
    summary;
  - Hajnal–Komjáth's 2003 work on shift graphs: not read.
- Treat novelty as unconfirmed.

## EPAD review (2 Jan 2027)

erdosproblemaday.com's AI review of this submission (uepndq) marked it **VERIFIED, as a partial result
about shift graphs**. It covers Theorem S, Theorem S⁺ and the Corollary; S⁺ and the Corollary rest on
the cited Todorcevic and Shelah theorems. The review rebuilt the Lean formalisation of Theorem S,
checked its axioms, replayed it and proved its own restatement from it, and a quick reading of the
written proofs found no gap. It does not cover Theorem S′, which is not in the Lean build and had one
quick reading. Its remark on the case 2^{<κ} < 2^κ is now in §3.4. Review:
https://erdosproblemaday.com/submission/uepndq

## 8. Independent review

Two blind referees checked the work. Each was a separate Claude session that saw only the part it
reviewed, not our notes or this package.

**Referee 1** checked Theorem S, Theorem S′ and their surrounding text.
- **What it checked.** The proofs line by line; the cardinal arithmetic; the small cases κ = ℵ1
  (under CH and under ¬CH) and κ = ℵ2. It found no counterexample.
- **Verdict: HOLDS WITH FIXES.** The proof of Theorem S is correct as written, and so is S′.
- **Novelty: PROBABLY NEW.** No source was found. The ingredients are classical, and it may be
  folklore.
- **Fixes applied:**
  - F1: §3.0 is stated for infinite ν only.
  - F2: the trivial case of S′ is dropped.
  - F3: an overclaim about Galvin's graph Sh_2((2^ℵ0)⁺), which lies below Theorem S's threshold, is
    removed.
  - F4: its optional strengthening through Todorcevic's colouring is included as Theorem S⁺.

**Referee 2** checked S⁺, the Corollary and the citations.
- **Sources it checked:** [Tod87] §5 through the OCR layer of the scanned paper, Rinot 2011/2012
  [Ri11], Poór–Rinot [PR23], the abstract of [RT13], and Eisworth [Ei07, Ei10].
- **Verdicts.** S⁺: **HOLDS WITH FIXES**. Corollary: **HOLDS WITH FIXES**. The mathematics is correct.
- **Fixes applied:**
  - the precise pointer [Tod87, §5, (5.1)–(5.2)] with the Solovay splitting step;
  - the label "[16] (= [Tod87])" in the Rinot quote, and the published version of [Ri11];
  - [RT13] in full, crediting Shelah and Moore for earlier cases of the rectangular form;
  - removal of the wrong justification "that is why S⁺ needs ρ regular";
  - S⁺ strengthened to every ρ ≥ κ^{<κ} with cf ρ ≥ κ, through Shelah's Pr₁ for singular ρ, with the
    Lemma cf(κ^{<κ}) ≥ κ;
  - the Corollary's exception dropped, and §3.5(iii), §4 and §5 updated to match.

The strengthened S⁺, the Lemma and the exception-free Corollary follow referee 2's own outline; the
text as written here was not reviewed again. Theorem S and its proof are unchanged throughout. These are
AI checks, not human ones.

## 9. Scope

- Proved, in ZFC: Theorem S and Theorem S′.
- Proved, in ZFC: the Lemma cf(κ^{<κ}) ≥ κ.
- Proved, in ZFC, from the cited theorems [Tod87] (Theorem A) and [Sh:g] (Theorem B): Theorem S⁺ and
  the Corollary.
- Not formalised in Lean.
- No human has checked the proofs.
- Nothing here settles #1175 or #739.

## Lean formalization (added 31 Dec 2026, after submission uepndq)

Theorem S is formalized in Lean 4 with Mathlib, in [`lean/`](lean/): no `sorry`, no `axiom`, no `native_decide`. `#print axioms ShiftGraph1175.theorem_S` reports exactly `[propext, Classical.choice, Quot.sound]`, and so do the other 15 main declarations (`lean/logs/check-lean.txt`).

* **Statement.** `ShiftGraph1175.TheoremS` in `lean/ShiftGraph1175/Defs.lean`. It uses Formal Conjectures' `SimpleGraph.chromaticCardinal`, copied verbatim from FC at 384a0d0 with its Apache-2.0 header, and has the same shape as the conclusion of FC's `erdos_1175`: a subgraph `H` with `H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ`. The FC copies are checked byte for byte against FC's git objects (`lean/logs/statements.txt`). `exists_admissible_nu` shows that the hypotheses are satisfiable for every regular uncountable κ.
* **Also formalized.** Claims 1 and 2, the Lemma cf(κ^{<κ}) ≥ κ, and Theorem S⁺ and the Corollary. S⁺ and the Corollary are proved from the Todorcevic and Shelah colouring theorems, stated as explicit hypotheses (`CitedTheoremA`, `CitedTheoremB`), not axioms. Their Lean wording is ours and has not been reviewed. §3.0 and Theorem S′ are not formalized.
* **Checks.** `lean/scripts/check.sh` runs the statement check, a source audit, a fresh build with no warnings, negative controls (three tampered statements are rejected, and a `sorry` version reports `sorryAx`) and a `leanchecker` kernel replay of every module.
* **Environment.** Lean v4.35.0-rc2, Mathlib 065356127b1dc0016f66b7283ce0ce2c4055aa55. Builds ran offline in a macOS sandbox. FC main is now on Lean v4.36.0; the copied definitions mean the same on both pins.
* **Observation from formalizing:** the proof of S⁺ does not use the regularity of κ (`theorem_S_plus_of_not_regular`, from Todorcevic's theorem with ρ = (κ^{<κ})⁺, so for μ ≥ (κ^{<κ})⁺⁺). A blind Claude referee confirmed it; the sharper Corollary′ (§3.4′) supersedes it and is not formalized.

## References

- [EH68] P. Erdős, A. Hajnal, On chromatic number of infinite graphs, in: Theory of Graphs (Tihany 1966),
  Academic Press, 1968, 83–98.
- [EHR65] P. Erdős, A. Hajnal, R. Rado, Partition relations for cardinal numbers, Acta Math. Acad. Sci.
  Hungar. 16 (1965), 93–196.
- [ER60] P. Erdős, R. Rado, A construction of graphs without triangles having pre-assigned order and
  chromatic number, J. London Math. Soc. 35 (1960), 445–448.
- [Ga73] F. Galvin, Chromatic numbers of subgraphs, Period. Math. Hungar. 4 (1973), 117–119
  (not read).
- [HE72] C. C. Harner, R. C. Entringer, Arc colorings of digraphs, J. Combin. Theory Ser. B 13 (1972),
  219–225.
- [Ko88b] P. Komjáth, Consistency results on infinite graphs, Israel J. Math. 61 (1988), 285–294
  (not read).
- [KS88] P. Komjáth, S. Shelah, Forcing constructions for uncountably chromatic graphs, J. Symbolic Logic
  53 (1988), 696–707.
- [PR81] S. Poljak, V. Rödl, On the arc-chromatic number of a digraph, J. Combin. Theory Ser. B 31
  (1981), 190–198.
- [PR23] M. Poór, A. Rinot, A Shelah group in ZFC, arXiv:2305.11155.
- [Ri11] A. Rinot, Transforming rectangles into squares, with applications to strong colorings,
  Adv. Math. 231 (2012), no. 2, 1085–1099 (arXiv:1103.2838).
- [RT13] A. Rinot, S. Todorcevic, Rectangular square-bracket operation for successor of regular
  cardinals, Fund. Math. 220 (2013), no. 2, 119–128.
- [Mo06] J. T. Moore, A solution to the L space problem, J. Amer. Math. Soc. 19 (2006), 717–736.
- [Sh:572] S. Shelah, Colouring and non-productivity of ℵ2-c.c., Ann. Pure Appl. Logic 84 (1997),
  153–174.
- [Sh:g] S. Shelah, Cardinal Arithmetic, Oxford Logic Guides 29, Oxford University Press, 1994;
  Ch. II is [Sh:355], "ℵ_{ω+1} has a Jonsson algebra". Conclusion 4.1(a), p. 67, as stated in
  [Ei07, Ei10]; the book was not read.
- [Ei07] T. Eisworth, A note on strong negative partition relations, arXiv:math/0703647.
- [Ei10] T. Eisworth, Club-guessing, stationary reflection, and coloring theorems, Ann. Pure Appl.
  Logic 161 (2010), 1216–1243 (arXiv:0905.3754).
- [Tod87] S. Todorcevic, Partitioning pairs of countable ordinals, Acta Math. 159 (1987), 261–294;
  §5, (5.1)–(5.2).
- [Va99] Vázsonyi, Some of Paul's favourite problems (FC's source for the statement).
- erdosproblemaday.com: /problem/1175, /report/1175, /submission/7mjpvq, /submission/rrzjvv,
  /problem/739, /submission/eeam0i, /submission/al03pb, and the #739 write-up of 28 Dec 2026.
- Formal Conjectures: `FormalConjectures/ErdosProblems/1175.lean`, `739.lean`, `740.lean`.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) chose the
approach, found the proofs, searched the literature and wrote this text. The two blind reviews in §8
were done by separate Claude sessions. No human has checked the mathematics. No code from other repositories was
run.

## License

MIT (see LICENSE).
