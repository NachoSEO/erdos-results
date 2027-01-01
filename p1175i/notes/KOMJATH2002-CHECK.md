# Blind referee check: Komjáth 2002, Thm 3, against p1175c Theorem F

Written 2027-01-01 19:42:55 CET (`date`). Local files only. No code run, only `cat`/`sed`/`grep`/`strings`.

## 0. What was read

- **Komjáth, "Subgraph chromatic number"**: a local OCR text of the preprint (not shipped), 9 pages, all read.
  The sibling plain-text extraction is font-garbage and was not used.
  - The file is an author preprint dated "August 30, 2009" (probably the LaTeX compile date). The
    survey [Ko11, ref. 15] gives the publication as DIMACS Ser. Discrete Math. Theoret. Comput. Sci. 58
    (2002), 99–106. I assume that the theorem numbering matches the published version, but I have
    not checked this.
- **Komjáth survey [Ko11]**: the local PDF gives nothing useful with `strings` (compressed streams). I
  read a local text extraction of the survey (not shipped) in its place.
- **p1175c/README.md**: all 995 lines, closely at lines 1–40, §2, §4.4 (470–660), §5, §6, §7 and §8.
- I did **not** read `LIT.md`, `STATUS.md` or `PRIORITY-OMEGA1.md` in this folder. That keeps the check
  blind.

### OCR points where I reconstructed the text (possible doubt)

1. The order type of the regular members of A prints as "0". I read it as an ordinal ϑ. Below I write ϑ,
   and keep θ for max A.
2. "y-(a) cofinal in 1" is read as "γ⁻¹(β) is cofinal in λ for every β < ϑ".
3. The legality clause "then p|a|| Fa(x) = Fa (y) (and so that {x, Y; E Ya)" is read as
   "p↾α ⊩ F_α(x) = F_α(y) (and so {x,y} ∉ Y_α)". This is the only reading under which the later
   amalgamation step makes sense.
4. In Claim 1, "D& C s,(a)'" is read as "D^ξ_α ⊆ s^ξ_{γ(α)} ∖ root".
5. The primes in Theorems 4–5 were lost in the OCR. From the introduction, Thm 4 says: "λ ∈ S(X) singular ⇒
   λ ∈ S(X)′". Thm 5 says: "λ ∈ S(X)′ singular ⇒ λ ∈ S(X)".

None of these changes the conclusions below.

## 1. Theorem 3: statement, proof, and the S(X) question

**Definitions (p. 2).** Let X be a graph on V. Then I(X) = {ω < Chr(X|A) : A ⊆ V} and
S(X) = {ω < Chr(Y) : Y ⊆ X}. So they are the *uncountable* chromatic numbers of induced subgraphs and
of all subgraphs. Both contain Chr(X) when it is uncountable.

**Theorem 3 (exact).** "Assume that A is a closed set of uncountable cardinals such that if λ ∈ A is a
singular cardinal then λ ∈ A′. Then there is a ccc forcing which adds a graph X with I(X) = A."
- The proof ends: "The disjointized union X of the graphs {X_α : α < ϑ} will have I(X) = A (also,
  S(X) = A)."
- The introduction and the survey [Ko11 §2] state only I(X) = A.
- "Closed" must include sup A ∈ A, because I(X) always has the maximum Chr(X).

**Proof, reconstructed.**
- Let {κ_β : β < ϑ} list the regular members of A in increasing order, and let λ be a "sufficiently
  large regular cardinal".
- The forcing is a finite-support iteration of length λ:
  - **Stages β < ϑ.** Add a graph X_β on κ_β by finite conditions (s_β, g_β), with s_β ∈ [κ_β]^{<ω} and
    g_β ⊆ [s_β]². Extension keeps g′ ∩ [s_β]² = g_β, so undecided pairs inside s_β are non-edges.
  - **Stages α ∈ [ϑ, λ).** Use γ : [ϑ, λ) → ϑ with every fibre cofinal in λ. The bookkeeping hands over
    a subgraph Y_α ⊆ X_{γ(α)} and a proper colouring F_α : κ_{γ(α)} → δ(α) of it, with
    δ(α) < κ_{γ(α)}.
  - The iterand adds f_α : κ_{γ(α)} → ω by finite conditions, subject to: f_α(x) = f_α(y) and
    {x,y} ∈ X_{γ(α)} ⇒ F_α(x) = F_α(y).
  - So the generic f_α is a proper ω-colouring of Y_α. It is total, because a fresh colour is always
    legal.
- **Dense set.** There is a dense set of "determined" conditions: p↾α decides F_α on dom f_α, and
  dom f_α ⊆ s_{γ(α)}.
  - δ(α) can be taken to be a ground-model ordinal: a name for an ordinal < κ regular is bounded by ccc.
    The paper leaves this implicit.
- **Claim 1 (ccc).** Δ-system plus pigeonhole. The union of two conditions is a common extension.
  - The only cross pairs are x ∈ D^ξ_α and y ∈ D^{ξ′}_α. They are non-edges of X_{γ(α)}, so the legality
    clause is empty for them.
  - Verified.
- **Claim 2 (Chr X_β = κ_β).** Suppose F : κ_β → γ with γ < κ_β.
  - Pick p_ξ (ξ < κ_β) deciding F(ξ). Thin the family to κ_β many conditions with the same colour τ, a
    Δ-system, ξ ∈ s^ξ_β outside the root, and the *same value* ε_α of F_α(ξ) for the finitely many root
    coordinates α with γ(α) = β.
  - This pigeonhole needs δ(α) < κ_β with κ_β regular, and that is exactly why the bookkeeping only
    treats colourings with fewer than κ_β colours.
  - The one-edge amalgamation adds {ξ,ζ} to X_β. It is legal because F_α(ξ) = F_α(ζ) = ε_α at the only
    critical coordinates. It forces F(ξ) = F(ζ) = τ, a contradiction.
  - Verified.
- **S(X_β) = {κ_β}.** This is the bookkeeping step, which the paper only asserts ("with a certain
  bookkeeping"). I checked it.
  - Let Y ⊆ X_β in V[G] with Chr(Y) = δ < κ_β, witnessed by F. The pair (Y, F) has a nice name built from
    κ_β many countable antichains.
  - If cf(λ) = λ > κ_β, its support is bounded, so it is a P_α-name for some α < λ.
  - If, for every α < λ, the number of nice P_α-names for such pairs is ≤ λ, the bookkeeping lists (Y, F)
    at some stage α′ ≥ α in γ⁻¹(β). Names not forced to be of the right kind are replaced by trivial ones,
    as usual.
  - So f_{α′} is a proper ω-colouring of Y.
  - **Every** subgraph Y in the final model is caught, not only induced ones. Each such Y already lies in
    some V[G_α] (ccc, with cofinality λ above κ_β), and the iterand takes an arbitrary Y_α ⊆ X_{γ(α)}.
    Nothing "appears only at the end".
- **From components to X.** X = ⊔_β X_β, and Chr(Y) = sup_β Chr(Y ∩ X_β) for any Y ⊆ X.
  - Each term is ≤ ℵ0 or equal to κ_β. So an uncountable Chr(Y) is the sup of a non-empty set of κ_β's,
    which lies in A by closure. Hence S(X) ⊆ A.
  - Conversely, every singular member of A is a limit of *regular* members of A. (The least member of A
    above any μ < λ ∈ A is regular, by the limit-point hypothesis.) So each member of A is the chromatic
    number of a union of components, which is an induced subgraph. Hence A ⊆ I(X).
  - Since I(X) ⊆ S(X) ⊆ A ⊆ I(X), we get **I(X) = S(X) = A**.

**Verdict on Q1.** The proof is correct, with routine omissions (the bookkeeping count, the names, and
δ(α) being a ground ordinal), and it gives S(X) = A for all subgraphs. Each component X_β is itself a
graph on κ_β with S(X_β) = {κ_β}. Every subgraph of X_β has chromatic number ≤ ℵ0 or exactly κ_β.

**The continuum.**
- In V^P, λ ≤ 2^ℵ0 ≤ λ^ℵ0. Each stage adds a new real: X_β↾ω, and f_α↾ω by the fresh-colour density
  argument. The upper bound counts nice names.
- λ must satisfy cf λ > max A, so **2^ℵ0 > max A always**. The model fails CH, and no μ ≥ 𝔠 is touched.
- **λ = θ⁺ works, where θ = max A, if 2^θ = θ⁺ in V.**
  - |P_α| ≤ θ for α < θ⁺, so there are at most (θ^ℵ0)^θ = 2^θ = θ⁺ names per stage.
  - (θ⁺)^ℵ0 = θ⁺.
  - So **𝔠 = θ⁺**, with all cardinals preserved.
  - This is the same count as Theorem F's (R3)/(R5).
- The paper itself says only "sufficiently large regular" and never states 𝔠. The choice λ = θ⁺ is my
  reading, though a routine one.

## 2. Consequences for #1175 at κ = ℵ1

Here μ is a witness for κ iff every graph with χ = μ has a triangle-free subgraph with χ = κ.

**A = {ℵ_{ω+1}}.**
- In a ccc extension of *any* model there is a graph X on ℵ_{ω+1} with χ(X) = ℵ_{ω+1}. Every subgraph,
  triangle-free or not, has χ ≤ ℵ0 or χ = ℵ_{ω+1}.
- So X has **no subgraph at all** with χ = ℵ1, or with any χ in [ℵ1, ℵ_ω].
- Hence Con(ZFC) ⇒ Con(ZFC + "ℵ_{ω+1} is not a witness for ℵ1"), for the exact form and for the
  threshold form (χ ≥ μ) alike.
- This needs no L and no hypothesis on λ: ccc preserves cardinals.
- The same works for every regular μ ≥ ℵ2 (ℵ3, ℵ_{ω1+1}, …), and kills μ for every uncountable target
  below μ.
- In that model 𝔠 > ℵ_{ω+1}, so CH and GCH fail. Nothing is said under GCH.
- The paper does not control the *triangle-free* subgraphs of X, which may well have χ = ℵ_{ω+1}. So
  nothing follows for the "≥" problem.

**A = all cardinals in [ℵ2, θ]** (closed, and its singular members are limits).
- X = ⊔ X_β over the regular κ_β ∈ [ℵ2, θ], with S(X) = A ∌ ℵ1.
- For each μ ∈ [ℵ2, θ], the union of the components with κ_β ≤ μ has χ = μ and no ℵ1-chromatic
  subgraph. So every μ ∈ [ℵ2, θ] fails at ℵ1, in one model.
- With 2^θ = θ⁺ and λ = θ⁺ we get 𝔠 = θ⁺, and μ = ℵ1 fails in ZFC (Land). Hence **no uncountable μ < 𝔠
  is a witness for ℵ1, and every witness is ≥ 𝔠 = θ⁺**, with θ any cardinal ≥ ℵ2 such that
  2^θ = θ⁺.
- This is word for word the #1175 content of Theorem F's F1 and F4, in a stronger form: no
  ℵ1-chromatic subgraph at all.
- Side remark: with A = all cardinals in [ℵ1, θ] one model also kills every pair κ < μ ≤ θ, for every
  uncountable target κ. The successor diagonal μ = κ fails in ZFC (Land–Beltran). Only limit-diagonal
  targets (μ = κ limit) are left to Theorem F.

## 3. Item-by-item comparison with p1175c/README.md

"Ko02" means Komjáth 2002, Thm 3 and its proof.

| README item (line) | Anticipated by Ko02? | Why |
|---|---|---|
| Theorem F as a graph statement, λ > ℵ1: no uncountable independent set, all triangle-free (K_r-free) subgraphs countably chromatic, 𝔠 = λ⁺ (472–480) | **No** | Ko02's X_β is the opposite kind of graph: every set of size < κ_β induces a countably chromatic graph, so X_β has independent sets of every size < κ_β. Its triangle-free subgraphs are not controlled. Only the forcing pattern is shared (ccc finite-support iteration of finite ω-colourings, length λ⁺ over 2^λ = λ⁺). |
| Theorem F, λ = ℵ1 (30, 485) | Not Ko02; known from KS88 Thm 1, as the README says | — |
| F1, graph part: X↾μ has χ = μ and all triangle-free subgraphs countable (626–627) | **No** | as above |
| F1, #1175 part: no uncountable μ < 𝔠 = λ⁺ is a witness for ℵ1, in the exact and threshold forms, including limit and singular μ and successors of singulars; also the L bullet (628–632) | **Yes, in substance** | A = [ℵ2, λ], length λ⁺ over 2^λ = λ⁺, plus Land. The host is stronger (no ℵ1-chromatic subgraph at all). Caveat: the paper says "sufficiently large λ" and never states 𝔠, so λ⁺ is a routine reading. |
| F2: ZFC does not prove ℵ_α is a witness (α = 3, ω+1, ω1+1) (633–638) | **Fully** | A = {ℵ_α}, or the cardinals in [ℵ2, ℵ_α]. No L, no large-continuum bookkeeping needed. The sub-bullet "F2 adds something new only at successors of singular cardinals" is now false: it adds nothing. |
| F3: no ZFC bound for the "≥" problem provably below 𝔠 (639–647) | **No** | It needs *all* triangle-free subgraphs to be countable. Ko02 says nothing about them. For 𝔠 = ℵ2 it is in KS88 Thm 1. |
| F4: every witness for ℵ1 is ≥ 𝔠 = λ⁺, λ arbitrary (648–652) | **Yes, in substance** | Same as F1's #1175 part, with the same caveat. "Is 𝔠 a witness?" is open in both models. |
| Summary line 33–34 ("continuum as large as we like and no uncountable μ < 2^ℵ0 is a witness") | **Yes, in substance** | as F1 |
| Summary line 35 ("ZFC does not prove ℵ3, ℵ_{ω+1}, ℵ_{ω1+1} … is a witness") | **Fully** | as F2 |
| Summary line 36 ("≥" form) | **No** | as F3 |
| Summary lines 38–39 ("distinct content is the large continuum, which also covers successors of singular cardinals") | **Both claims anticipated** | The sentence must go. |
| §4.4 distinct content, bullet 1 (505–506) | **Yes** | Relative to the GCH claim, Ko02 already gives ℵ_{ω+1} etc. in ¬CH models. GCH stays open. |
| §4.4 distinct content, bullet 2 (507–508, F3) | **No** | stays |
| §5 table rows "μ = θ⁺", "successor of singular", "every μ < 𝔠 at once", "Below" (695–697, 708) | **Yes** | Ko02 must be credited first. |
| §6 item 3 distinct content (745–749): large 𝔠, successors of singulars, F3 | Bullets 1–2 **yes**; F3 **no** | |
| §7 "negative direction… Theorem F makes all μ < 𝔠 fail" (773) | **Yes** | credit Ko02 |
| §8 "Genuinely new content for #1175" (853–856) | "every μ < 𝔠 fails…" and "𝔠 successor of any λ": **yes**; F2, F4: **yes**; F3: **no** | |
| §8 "μ = ℵ2 is known in a stronger form (Komjáth 1988)" (857) | now every μ ≥ ℵ2 is known in the stronger form | |
| §2 [Ko11] "read in full" summary (108–122) | — | It omits the survey's §2 paragraph on [15] (S(X), I(X), "a ccc forcing adds X with I(X) = A"). That paragraph was the pointer to Ko02. |
| Title: "consistently no witness for ℵ1 below a large continuum" | **Yes** | A headline claim that is not new. Retitling is advised. |

**What Theorem F still adds.**
- The graph itself, for λ > ℵ1. It is new as far as found, with a high folklore-risk, as the README
  already says.
- **F3** (the "≥" problem).
- Minor: hosts that are triangle-free-specific, and that handle every uncountable target κ in one model,
  including the limit diagonal κ = μ.

For the exact form of #1175 at κ = ℵ1, Theorem F adds **nothing** beyond Ko02 + Land.

No mathematical conflict was found. Ko02's models have 𝔠 > max A, so they are consistent with DotCSV's
CH model, with Sh:347 (V = L) and with Theorem F.

## 4. Draft wording for p1175c/README.md (not applied)

**Update paragraph** (to go right after the "Results" list):

> **Update (1 Jan 2027): Komjáth 2002 already gives most of Theorem F's consequences for #1175.** After
> publishing we read P. Komjáth, "Subgraph chromatic number", DIMACS Ser. Discrete Math. Theoret.
> Comput. Sci. 58 (2002), 99–106 [Ko02] (an author preprint). Its Theorem 3 says: if A is a closed set
> of uncountable cardinals and every singular member of A is a limit of A, then a ccc forcing adds a
> graph X whose induced subgraphs have exactly the uncountable chromatic numbers in A. The proof notes
> that the same holds for all subgraphs. X is a disjoint union of graphs on the regular κ ∈ A, and every
> subgraph of the one on κ has chromatic number ≤ ℵ0 or exactly κ.
> - With A = {μ}, for μ regular ≥ ℵ2 (for example ℵ3, ℵ_{ω+1}, ℵ_{ω1+1}), there is consistently a
>   μ-chromatic graph with no ℵ1-chromatic subgraph at all. So our Corollary F2 is not new.
> - With A = the cardinals in [ℵ2, λ], and an iteration of length λ⁺ over 2^λ = λ⁺, we get 2^ℵ0 = λ⁺
>   and every μ in [ℵ2, λ] fails in the same way. The paper says only "sufficiently large length", so
>   λ⁺ is our reading, using the same count as (R3). With Land for μ = ℵ1, no uncountable μ < 2^ℵ0 is a
>   witness for ℵ1. So the #1175 parts of F1 and F4 are not new either, and Komjáth's hosts are
>   stronger.
>
> What remains of Theorem F:
> - the graph itself for λ > ℵ1 (no uncountable independent set, every triangle-free subgraph countably
>   chromatic);
> - Corollary F3 on the "≥" problem. Komjáth's proof does not control triangle-free subgraphs, so it says
>   nothing there.
>
> The survey [Ko11, §2] cites [Ko02]; we read the survey but missed this.

**Results list, Theorem F bullet** (lines 29–39). Replace everything from "So, consistently" to
"(§6)." with:

> - Consequence (F3): no ZFC bound for the "≥" form of the problem can be provably below 2^ℵ0. This is
>   its new consequence for #1175, as far as we found.
> - Consequence: consistently, 2^ℵ0 is as large as we like and no uncountable μ < 2^ℵ0 is a witness for
>   κ = ℵ1. So ZFC does not prove that ℵ3, ℵ_{ω+1}, ℵ_{ω1+1}, … is a witness. **This is not new.** It
>   already follows from Komjáth 2002, Thm 3, with hosts that have no ℵ1-chromatic subgraph at all (see
>   the Update).
> - A concurrent, unrefereed GCH construction (elcontemplador, §2) claims more on the threshold side.

**§4.4, "Theorem F's distinct content"** (504–508):

> - **Theorem F's distinct content.** Corollary F3 on the "≥" problem. The concurrent hosts are
>   triangle-free, and Komjáth's 2002 proof does not control triangle-free subgraphs, so neither says
>   anything about that problem. A large 𝔠 with every μ < 𝔠 failing, including ℵ_{ω+1}, is not
>   distinct: it follows from [Ko02, Thm 3]. Under GCH, successors of singular cardinals remain open.

**F1**, at the end of the first sub-bullet (after "successors of singular cardinals."):

> This consequence is not new: for λ ≥ ℵ2 it follows from [Ko02, Thm 3] with A = the cardinals in
> [ℵ2, λ], and Land covers μ = ℵ1 (see the Update).

**F2**. Replace the last two sub-bullets (636–638) with:

> - Not new: ℵ1 fails in ZFC (Land). For α ≥ 2, [Ko02, Thm 3] with A = {ℵ_α} (or the cardinals in
>   [ℵ2, ℵ_α]) already gives a ccc model in which some ℵ_α-chromatic graph has no ℵ1-chromatic subgraph
>   at all.

**F4**. Add:

> As with F1, this already follows from [Ko02, Thm 3] with Land.

**§5 table.**
- Rows μ = θ⁺ and "successor of a singular cardinal": replace "(Theorem F, λ ≥ μ)" and "(Theorem F, Cor.
  F2)" with: "([Ko02] Thm 3, A = {μ}: no ℵ1-chromatic subgraph at all; also Theorem F)". Add "Komjáth
  2002" first in the "Who" column.
- Row "every uncountable μ < 𝔠, at once": "Consistently none is a witness, with 𝔠 = λ⁺ for any
  uncountable λ (¬CH): [Ko02] Thm 3 with A = [ℵ2, λ], plus Land; also Theorem F." Who: "Komjáth 2002,
  Land; Theorem F; for λ = ℵ1, Land alone".
- "Below" (708): "Consistent failure is known for every μ < 𝔠 (Komjáth 2002 with Land; also Theorem F,
  ¬CH)…".

**§6 item 3** (739–749):

> 3. **Theorem F, compared with earlier and concurrent work.** That every μ < 𝔠 fails at κ = ℵ1, with 𝔠
>    the successor of any uncountable λ and including ℵ_{ω+1} (F2), already follows from Komjáth 2002,
>    Thm 3, with Land. The concurrent GCH claim, if correct, is stronger on the threshold side. **Theorem
>    F's distinct content** is the graph itself for λ > ℵ1, and F3 on the "≥" problem.

**§7** (773): "Komjáth 2002, Thm 3 (with Land), and Theorem F (¬CH) make all μ < 𝔠 fail, and nothing at
or above 𝔠."

**§8, Theorem F** (853–858):

> - Its #1175 consequences at κ = ℵ1 are **not new**. Komjáth 2002, Thm 3 [Ko02], with Land, already
>   gives models with 𝔠 = λ⁺ in which every uncountable μ < 𝔠 fails, including limit and singular μ
>   and successors of singular cardinals, and in a stronger form. So F2 is not new, nor are the #1175
>   parts of F1 and F4.
> - New for #1175, as far as found: F3 only.

Also add [Ko02] to "Sources searched", and add this line to §2 under [Ko11]: "§2 also cites [Ko02]: for
closed A, a ccc forcing adds X with I(X) = A (see the Update)."

**References:** [Ko02] P. Komjáth, Subgraph chromatic number, DIMACS Ser. Discrete Math. Theoret. Comput.
Sci. 58 (2002), 99–106.

**Title (advised):** replace "and consistently no witness for ℵ1 below a large continuum" with "and no
ZFC '≥' bound below a large continuum".
