# PRIORITY-OMEGA1: is "ℵ_{ω+1} has a killer" (consistently, under GCH) already known?

Written viernes, 1 de enero de 2027, 19:32:50 CET. Web: 7 searches and 4 fetches (log in §6). No code was run. The
memorial PDF's text was pulled with the macOS Spotlight importer (`mdimport -t`), as in STATUS.md. erdosproblems.com
and mathoverflow.net were not fetched.

Labels: **READ** = statement read at source this session (or in the earlier LIT-CHECK downloads, re-read today);
**READ-2** = via a secondary source, named; **ABSTRACT** = publisher abstract only.

## 0. Bottom line

- **Under GCH (indeed under 2^ℵ0 < ℵ_ω): not anticipated, as far as found.** No published, arXiv or EPAD/GitHub source
  gives a model with 2^ℵ0 < ℵ_ω and a graph of chromatic number ℵ_{ω+1} (or of any successor of a singular
  cardinal) with no subgraph, triangle-free or not, of chromatic number exactly ℵ1.
- **Without GCH it IS anticipated, in a strong form: Komjáth 2002, Thm 3** (§2.1). A ccc forcing adds a graph X on
  ℵ_{ω+1} with χ(X) = ℵ_{ω+1} in which *every* subgraph is countably chromatic or ℵ_{ω+1}-chromatic. It also has
  2^ℵ0 > ℵ_{ω+1}, the same regime as our Theorem F. **Cite it. It also seems to anticipate the core of Theorem F (§2.1,
  last bullet).**
- Everything at ℵ_{ω+1} in the Shelah/Rinot/Lambie-Hanson line is **size incompactness**: all subgraphs of size ≤ ℵ_ω
  are countably chromatic. That is a different property from having no ℵ1-chromatic subgraph, and none of those
  papers claims the latter. Our p1175sing Prop 2.1 even shows that Rinot's graph interpolates.

## 1. The distinction used throughout

- (INC) χ(G) = λ⁺ and every subgraph of **size** ≤ λ is countably chromatic ("(ℵ0, λ⁺)-chromatic"; Rinot, LHR).
- (GAP) χ(G) = μ and **no** subgraph has χ exactly ℵ1 (Galvin's question, #739). "Killer" = (GAP) restricted to
  triangle-free subgraphs.
- (INC) does not imply (GAP): an ℵ1-chromatic subgraph may have size λ⁺. Sh:347 Thm 4.1 produces exactly such
  subgraphs in L.

## 2. Sources, what each proves, and the verdict

### 2.1 Komjáth, *Subgraph chromatic number*, DIMACS Ser. Discrete Math. Theoret. Comput. Sci. 58 (2002), 99–106
(author's file kope.web.elte.hu/html/p30.pdf; READ: our OCR from LIT-CHECK, a local OCR text of that file, not shipped)
- **Thm 3 (verbatim):** "Assume that A is a closed set of uncountable cardinals such that if λ ∈ A is a singular
  cardinal then λ ∈ A′. Then there is a ccc forcing which adds a graph X with I(X) = A."
  - In the proof: "The disjointized union X of the graphs {X_α : α < θ} will have I(X) = A (also, S(X) = A)."
  - The method is a finite-support iteration of "sufficiently large regular" length λ. It adds X_α on each regular
    κ_α ∈ A, then uses bookkeeping to add a finite-condition ω-colouring to every (spanning, non-induced) subgraph
    Y ⊆ X_α that has a colouring with < κ_α colours. "So we make sure that the spectrum of X_α contains only κ_α."
  - Claim 2: χ(X_β) = κ_β.
  - No ground-model hypothesis is stated.
- **Take A = {ℵ_{ω+1}}.** This gives a graph on ℵ_{ω+1} with χ = ℵ_{ω+1} and S(X) = {ℵ_{ω+1}}. So there is no subgraph
  with χ = ℵ1, and none with any uncountable χ below ℵ_{ω+1}. Hence ℵ_{ω+1} is consistently not a witness for ℵ1.
- **Continuum.** The iteration adds λ Cohen reals, and λ must exceed the cardinals in A for the bookkeeping to work.
  So 2^ℵ0 ≥ λ > ℵ_{ω+1}: **GCH fails.** The graph need not be triangle-free, but (GAP) makes that irrelevant for
  "killer".
- **Caveats.** S(X) = A is stated only parenthetically, inside the proof. The 2011 survey (Discrete Math. 311, p. 1449,
  READ) repeats only I(X) = A, and says "For S(X) we only have the second of the above two properties" (this is about
  ZFC facts, not the forcing). My reading of the bookkeeping (spanning subgraphs with a total colouring F_α) supports
  S(X) = A. Not refereed.
- **Verdict: anticipates PARTLY** (the non-GCH case, in a stronger form; it says nothing under GCH).
- **Side effect on Theorem F (please check).** Take A = all cardinals in [ℵ2, θ]. This set is closed, and its singular
  members are limit points.
  - Each regular μ in A gets a component X_μ with S = {μ}.
  - Each singular μ in A is the χ of the disjoint union of the X_κ, κ < μ regular, whose spectrum stays inside A.
  - So one ccc extension with 2^ℵ0 = λ > θ makes every uncountable μ ≤ θ a non-witness (ℵ1 by Land).
  - This looks like the core of Theorem F's "every uncountable μ < 𝔠 fails at once". Our map (p1175c §5, p1175sing
    STATUS) lists only Komjáth 1988 and does not credit this. F2–F4 and the exact 𝔠 = λ⁺ may still be ours.

### 2.2 Other published sources (none anticipates the GCH result)

| Source | What it proves | Status | Verdict for ℵ_{ω+1} under GCH |
|---|---|---|---|
| Galvin, *Chromatic numbers of subgraphs*, Period. Math. Hungar. 4 (1973) 117–119 | 2^ℵ0 = 2^ℵ1 < 2^ℵ2 ⇒ a graph with χ ≥ ℵ2 and no **induced** ℵ1-chromatic subgraph | READ-2 (Komjáth survey; LHR Results 2.1) | none (induced only; ¬GCH) |
| Komjáth, *Consistency results on infinite graphs*, Israel J. Math. 61 (1988) 285–294 | Con: \|X\| = χ(X) = ℵ2 with no subgraph (induced or not) of χ ℵ1, with 2^ℵ0 = ℵ3. Also (ℵ0, ℵ1)-chromatic of size ℵ_{ω1} with 2^ℵ0 = ℵ_{ω1+1} | READ-2 (survey; LHR; Rinot 2015) | none (ℵ2 only; ¬GCH) |
| Baumgartner, *Generic graph construction*, JSL 49 (1984) 234–240 | Con(GCH + a graph of size and χ ℵ2 whose subgraphs of size ≤ ℵ1 are countably chromatic) | ABSTRACT (Cambridge) | none (INC at ℵ2 only). Larson's memorial (arXiv:1705.02219 §3.13, READ) says this is "a negative answer to Galvin's problem". That is an overreading: INC does not give GAP, and Komjáth's survey credits the original problem to Komjáth 1988 |
| Foreman–Laver 1988 (huge) | GCH + every graph of size and χ ℵ2 has a subgraph of size and χ ℵ1 | READ-2 (Larson memorial) | none (positive, ℵ2) |
| Shelah, Sh:347, *Incompactness for chromatic numbers of graphs*, Tribute to Erdős (1990) 361–371 | V = L: Thm 4.1 (regular-size hosts with small initial segments have an exactly θ-chromatic subgraph). The survey quotes it as: \|X\| < κ^{+κ} and χ(X) > κ ⇒ an induced κ-chromatic subgraph (LIT-CHECK 2a caution). §5 Thm 5.2: in the Ben-David–Magidor model (GCH + supercompact), compactness at ℵ_{ω+1}. Thm 1: GCH-preserving INC at λ with cf λ = ω1 | READ (LIT-CHECK) | none; **a constraint**. In L there is no GAP graph of size < ℵ_{ω1} with χ > ℵ1, so our GCH model must really differ from L at ℵ_{ω+1} |
| Rinot, *Chromatic numbers of graphs — large gaps*, Combinatorica 35 (2015) 215–233 | □_λ + CH_λ, λ singular ⇒ (ℵ0, λ⁺)-chromatic graph of size λ⁺. Without 0^♯, at every singular strong limit | READ (rinot12) | none (INC). Our Prop 2.1: it interpolates, so it is not a killer |
| Lambie-Hanson–Rinot, *Reflection on the coloring and chromatic numbers*, Combinatorica 39 (2019) 165–214, arXiv:1708.06929 | Thm B(2): GCH + □(λ⁺), λ singular ⇒ (ℵ0, λ⁺)-chromatic graph of size λ⁺ (triangle-free, Lemma 2.10). Thm A(7b): Refl(ℵ_{ω+1}) + E(ℵ0, ℵ_{ω+1}). §5: chromatic *spectrum* under forcing, not under subgraphs | READ (lhr.txt) | none (INC) |
| Todorcevic 1983/BSL 2011; Shelah, Acta Math. Hungar. 139 (2013) | non-reflecting stationary sets ⇒ INC | READ-2 (LIT.md) | none (INC) |
| Jirattikansakul–Oren–Rinot, arXiv:2412.13584 | a model of chromatic compactness at singular λ for graphs of size λ⁺ (θ with cf θ > cf λ) | READ (LIT-CHECK 5) | none (compactness) |
| Komjáth 2002, Thms 4–5 (ZFC) | a singular λ in S(X) is a limit point of S(X); S(X) is closed at singular limits | READ | constraint (§3) |

### 2.3 Concurrent AI-assisted work (not literature; checked so as not to miss a rival claim)
- **Ruth Wang** (github Hatsuyuki-Ruth/relative-consistency; Lean): Con(ZFC) ⇒ Con(ZFC + GCH + a triangle-free graph
  needing ℵ2 colours with no subgraph needing exactly ℵ1). ℵ2 only, nothing at singular successors. READ (README).
- **palmentropyc/erdos-739** (Seijo): a CH model at (ℵ2, ℵ1). It says the GCH case is open. READ-2 (search snippet).
- **Yi Yu**, Zenodo 10.5281/zenodo.24733752: under GCH, χ(G) = n⁺ with n singular ⇒ a subgraph of χ n. This is a
  positive constraint (§3). It records "the full problem under GCH remains open".
- **Lopez** (EPAD #739, 96a4h8): a huge cardinal gives GCH + full Galvin interpolation. Positive.
- **EPAD pages /problem/1175 and /problem/739** (fetched): no submission mentions ℵ_ω, ℵ_{ω+1}, singular successors or a
  GCH killer there. **elcontemplador**: successors of regulars only (known to us).

## 3. Why the GCH case is different in kind (for the write-up)

- Suppose 2^ℵ0 < ℵ_ω, as under GCH. By the Lopez/Yu lemma (p1175sing Lemma 1.1, a ZFC lemma), every G with
  χ(G) = ℵ_{ω+1} has a subgraph with χ = ℵ_ω. By Komjáth 2002 Thm 4, S(G) is then cofinal in ℵ_ω.
- So a GCH killer of ℵ_{ω+1} must have a rich spectrum that still omits ℵ1. Komjáth's method, which makes
  S(X) = {ℵ_{ω+1}} by adding many Cohen reals, is impossible there.
- Our result (GCH, triangle-free, S(G) ∌ ℵ1 but ∋ ℵ_ω) is therefore not a variant of Thm 3. It is also consistent with
  all the constraints above: L only rules out small hosts, and the BDM model is a different model.

## 4. Recommendations

1. In the ℵ_{ω+1} write-up, state the novelty as "first GCH model (first model with 2^ℵ0 < ℵ_ω) in which a successor of a
   singular cardinal is not a witness". Cite Komjáth 2002 Thm 3 for the large-continuum case, and Sh:347 (L) and
   Lopez/Yu as constraints.
2. Re-audit Theorem F's novelty against Komjáth 2002 Thm 3 with A = Card ∩ [ℵ2, θ] (§2.1, last bullet). Update the map
   rows "every uncountable μ < 𝔠, at once" and "μ = successor of a singular cardinal" in p1175c/p1175d.
3. Drop any reliance on Larson's claim that Baumgartner 1984 answered Galvin negatively. The abstract shows INC only.

## 5. Not checked
- The full text of Komjáth 1988 and Baumgartner 1984 (abstract or secondary sources only).
- Whether Shelah has a later paper on S(X) at singular successors. Searches found none.
- The BSL 2025 version of Komjáth's problem list (the 2024 preprint was grepped earlier: nothing on this).

## 6. Search log
- S1 "ℵ_{ω+1} no subgraph χ ℵ1 GCH": Soukup² notes (coloring number), the palmentropyc repo, the Larson memorial.
- S2 Lambie-Hanson at singular successors: the LHR paper and Knaster papers (nothing on GAP).
- S3 Galvin/GCH: Yu Zenodo, palmentropyc-b.
- S4 pseudo-Prikry: nothing on graphs.
- S5 Shelah "successor of a singular" / ℵ1-chromatic subgraph: nothing new (our own repo, Džamonja–Shelah universal
  graphs).
- S6 #739 ℵ_{ω+1}: Hatsuyuki-Ruth, Javilop, formal-conjectures (open under GCH).
- S7 Baumgartner 1984 abstract.
- F1 EPAD /problem/1175. F2 arXiv:1705.02219 (PDF; §3.13 read). F3 Hatsuyuki-Ruth README. F4 EPAD /problem/739.
- Local: a local copy of the survey, not shipped (READ in full), and the LIT-CHECK texts p30_ocr, lhr, rinot12
  (re-read).
