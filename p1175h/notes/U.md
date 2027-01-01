# U.md: the inputs U1–U5 of the game reduction at η = ℵ_ω, and the conditional theorem

Written 1 Jan 2027. Labels: **PROVED** (complete argument here, self-checked), **SKETCH**, **HOPE**.
Referee record: §11.

Sources. [Elc26] = elcontemplador, github.com/elcontemplador/erdos-1175-chromatic-gaps at commit 79693fd. The text
read is the local copy `p1175sing/ext/elc/0{0..5}-*.md`, checked against the tree of 79693fd by git blob SHA-1 (all
identical; STATUS.md). "§n of [Elc26]" means its file 0n. [R] = `p1175reply/REPLY.md`, [D] = `p1175d/repo/README.md`,
[E] = `p1175e/repo/README.md`, [S] = `p1175N2/SINGULAR.md`.

## 0. Summary

| item | before (REPLY.md) | now |
|---|---|---|
| U1 local colouring facts at cf ω | one sentence false; repair SKETCH | **PROVED**: Theorem U1 (§3), with legality (L3′) and direct omission checks |
| U2 fusion, Λ-cc, realising answers, supports ≤ η | SKETCH | **PROVED**: Lemmas 4.2–4.8 (§4) and Claim 6.8 (§6) |
| U3 scheduling without ♦ | SKETCH | **PROVED**: phases, Lemma 6.1 (§6) |
| U5 λ requests; repair by (W) | FAILS as written; repair SKETCH | repair **PROVED** in the game 𝔊^{T,W}_η (§5, Lemmas 5.2–5.4) |
| (W) for the H-realisation rows | SKETCH (a count) | **PROVED** modulo [S] Thm B and [E] Lemma 8.2 (§9, a covering, no count needed) |
| U4 [Elc26] Theorem B | third-party, one AI review | §§1, 3–5 re-proved here in η-form; §2 re-read, no error found, not used (§7); exact hypotheses of the η-version listed |
| Conditional theorem | SKETCH | **PROVED** (Theorem 8.1): Row wins 𝔊^{T,W}_η in a GCH model V ⇒ a cardinal- and GCH-preserving extension of V has a killer of η⁺ |

What is still open is exactly the hypothesis of Theorem 8.1: a winning strategy for Row. Its label layer is won in
L[K][G_P] ([R] Remark 1.1, now also with (W) by §9); its reply layer is (Q3*) of [R] §3, not touched here.

□_{ℵ_ω} is **not** used anywhere in the reduction (§§2–8). It enters only through the rows (§9).

## 1. Setting and the game

- η is a singular cardinal of cofinality ω, V ⊨ ZFC + GCH (so η is a strong limit), λ = η⁺, Λ = λ⁺. Fix regular
  uncountable μ_0 < μ_1 < … cofinal in η; for η = ℵ_ω take μ_n = ℵ_{n+1}.
- GCH facts used: (G1) λ^η = λ^{<λ} = λ and Λ^λ = Λ; (G2) 2^ν < η for ν < η; (G3) ω1^ν = 2^ν = ν⁺ for ℵ1 ≤ ν < η;
  (G4) 2^ρ = ρ⁺ for every infinite ρ.
- E* = {4, 6, 8, …}. τ(n) = 2n + 4 transports ω onto E* (used for rows).

**Definition 1.1 (the game 𝔊^{T,W}_η).** It has λ steps; D_a = a × η.
- At step a **Row** plays (z_a, T_a, 𝒲_a): z_a: D_a → ω, T_a ⊆ a, and 𝒲_a ⊆ [D_a]^{<η} with |𝒲_a| ≤ η.
- Then **Opponent** plays (k_a, u_a): k_a < η and u_a: D_a → ω1.
- For b < a, J_ba = {j ∈ D_b : z_b(j) = z_a(j)}. The pair (b, a) is *targeted dangerous* if b ∈ T_a and |J_ba| < η.
- Row's move at a is *faulty* if some targeted dangerous (b, a) has J_ba ⊄ W for every W ∈ 𝒲_b.
- A targeted dangerous (b, a) is a *match* if k_b = k_a and u_b↾J_ba = u_a↾J_ba.
- The play stops at the first step a at which Row's move is faulty (**Opponent wins**) or, Row's move not being faulty,
  a match (b, a) occurs (**Row wins**). If neither ever happens, Opponent wins.

This is [R] §1's 𝔊^{T,W}_η; with T_a = a and no 𝒲 it is 𝔊_η of [D] §7.4. Winning 𝔊^{T,W}_η is harder for Row than
winning 𝔊^T_η or 𝔊_η.

## 2. The graph order Q_η

**Definition 2.1.** A condition q has a length ℓ_q < λ, which is 0 or a successor ordinal, and assigns to each
y < ℓ_q one type:
- *top*: cf y = ω, with a label p(y) and a ladder L_y ⊆ y, strictly increasing, cofinal in y, of order type η, with
  p(y) < min L_y;
- *record*: y a limit ordinal, with x_y ⊆ y strictly increasing and cofinal in y, of order type a limit ordinal < η;
- *mark*: y a limit of uncountable cofinality;
- *blank*: y not a limit of uncountable cofinality.

(So every limit of uncountable cofinality is a record or a mark.) The *tests* of q are the sets L_y and x_y. q is
*legal* if:
- (L1) if t is a top, U a test, t ∈ U and U ∩ t ≠ ∅, then p(t) > sup(U ∩ t);
- (L2) if U is a test and β is a limit point of U with 0 < β < sup U, then β is a record and x_β = U ∩ β;
- (L3′) every mark y carries a club C ⊆ y containing no record and **no top**.

Q_η is the set of legal conditions; q′ ≤ q iff q′ end-extends q (ℓ_{q′} ≥ ℓ_q, the same data below ℓ_q). The graph
G_q has vertex set ℓ_q and edges {t, y} for y a top and t ∈ L_y. ("New" and "old" below always refer to ℓ_q.)

This is [Elc26] §1 with θ replaced by η, except: tops have cofinality ω, not η (there are no points of cofinality
η); records of any limit type < η sit at any limit; (L3′) adds "no top". At a regular θ the last clause is automatic
(the limit points of a continuous sequence of length cf y ≤ θ have cofinality < θ, so they are not tops); at η it is
not, because tops have cofinality ω ([R] U1, Repair (b)).

**Fact 2.2 [PROVED].**
- (a) Every test is independent, and G_q is triangle-free.
- (b) (Uniqueness.) Let β be a limit and U a test with U ∩ β cofinal in β. If β = sup U, U is the ladder or record at
  β. If β < sup U, β is a record and U ∩ β = x_β. Hence: no test is cofinal in a mark or a blank; if β is a top, the
  only test cofinal in β is L_β; if β is a record, every test cofinal in β meets β in x_β.
- (c) (Appending.) For q ∈ Q_η and δ < λ there is q′ ≤ q with ℓ_{q′} > δ; and there is q′ ≤ q with a top y′ such
  that p(y′) ≥ max(δ, ℓ_q), so that L_{y′} ∩ ℓ_q = ∅.

*Proof.* (a) If s < t lie in a test U and {s, t} is an edge, then t is a top and s ∈ L_t, so s > p(t) > sup(U ∩ t) ≥ s
by (L1). A triangle x < w < y has y a top with x, w ∈ L_y (only tops have earlier neighbours, and exactly their
ladder), and {x, w} is an edge inside the test L_y.
(b) Tests at a point y are cofinal in y, so β = sup U forces U to be the test at β. If β < sup U, apply (L2). A top
is not a record, so at a top only the first case occurs.
(c) Let b = max(ℓ_q, δ + 1). Define q′ of length b + η + 1. Points in [ℓ_q, b]: mark if a limit of uncountable
cofinality, else blank. Points b + i + 1 (i < η): blank. Points b + i, i < η a nonzero limit: record with
x_{b+i} = {b + i′ + 1 : i′ < i} (limit type i < η). Point b + η: top with p = b and L = {b + i + 1 : i < η} (type η,
cofinal, cf(b + η) = ω, p < min L). (L1): the new tests consist of blanks. (L2): the limit points of
{b + i′ + 1 : i′ < i} below its sup are the b + i″ (i″ < i limit), which carry the right records. (L3′): a mark y in
(ℓ_q, b] uses the club (ℓ_q, y), which contains only blanks and marks. For the first claim stop at length b + 1. ∎

## 3. U1: the local colouring facts at cofinality ω

A *table* for q is a map f: ℓ → ω with ℓ ≤ ℓ_q. It is *good* if for every test U of q, f[U ∩ ℓ] omits infinitely
many odd numbers ([Elc26] §1's definition, on **all** tests). f is *proper* on an edge if the endpoints get different
values.

**The false sentence.** [Elc26] §1: "A whole ladder has its colour set witnessed on some proper accumulation prefix
since θ > ω is regular." It is used only to prove "on a successor segment goodness need only be checked on the records
within it". At ladder type η both statements are false [PROVED, [R] U1]: give the μ_m-th point of L_y the value
2m + 1 and every other point an even value; every record x_β ⊆ L_y (a proper prefix of type < η) contains only
finitely many μ_m-th points, yet the ladder uses every odd number.

**Theorem U1 (repaired local facts) [PROVED].** Let q ∈ Q_η.
- (a) (LF1.) For α ≤ β ≤ ℓ_q there is c: [α, β) → ω, proper on every edge of G_q inside [α, β), with
  c[U ∩ [α, β)] finite for every test U.
- (b) (LF2.) Let ℓ ≤ ℓ′ ≤ ℓ_q, let f: ℓ → ω be good (not necessarily proper), and optionally let y* ∈ [ℓ, ℓ′) have
  no neighbour below ℓ and let n* ∈ ω. Then there is f′ ⊇ f on ℓ′ with f′(y*) = n*, proper on every edge with an
  endpoint in [ℓ, ℓ′), with f′[U ∩ [ℓ, ℓ′)] finite for every test U; in particular f′ is good. f′ can be chosen by a
  fixed function of (q, ℓ′, f, y*, n*).
- (c) (LF3′, persistence.) Let q′ ≤ q and ℓ ≤ ℓ_q. For every test U′ of q′ that is not a test of q, U′ ∩ ℓ is finite
  or equals x_β ∪ F with x_β a record of q and F finite. Hence a table f: ℓ → ω is good for q iff it is good for q′.
- (d) (Replacement for the false sentence.) Goodness is checked on **all** tests, records and ladders. In every place
  where [Elc26] creates a test, the η-construction checks omission on it directly: tests inside an extension interval
  by (b); records and the ladder built by the trial by Claim 6.5; the fusion rule creates no tests (Lemma 4.4).

**Lemma 3.1 (the extension step) [PROVED].** Let α ≤ γ ≤ β ≤ ℓ_q. Let f: [α, γ) → ω be such that f[L_t ∩ [α, γ)]
omits infinitely many odd numbers for every top t ∈ [γ, β). Let c: [γ, β) → ω be proper on the edges inside [γ, β),
with finite image on every test. Optionally let y* ∈ [γ, β) have no neighbour in [α, γ), and n* ∈ ω. Then there is
f′ ⊇ f on [α, β) with f′(y*) = n*, proper on every edge inside [α, β) with an endpoint in [γ, β), and with
|f′[U ∩ [γ, β)]| ≤ |c[U ∩ [γ, β)]| + 2 for every test U.

*Proof.* Call v ∈ [γ, β) *exceptional* if it has a neighbour in [α, γ); then v is a top with L_v ∩ [α, γ) ≠ ∅, and
v ≠ y*.
- *A test U contains at most one exceptional vertex.* If v < v′ are exceptional and in U, then v ∈ U ∩ v′, so
  p(v′) > sup(U ∩ v′) ≥ v ≥ γ by (L1), and L_{v′} ⊆ (p(v′), v′) misses [α, γ). Contradiction.
- *Definition.* Let ι be an injection of ω into the even numbers other than n*. Put f′(y*) = n*, f′(v) = ι(c(v)) for
  the other non-exceptional v ∈ [γ, β). Then, in increasing order, give each exceptional v an odd value that is not in
  f[L_v ∩ [α, γ)], is ≠ n*, and is ≠ f′(w) for the at most one exceptional w ∈ L_v. Such a value exists by the
  hypothesis on f.
- *Properness.* Let {w, v} be an edge, w < v, v ∈ [γ, β); so v is a top and w ∈ L_v. If w < γ, v is exceptional and
  f′(v) ∉ f[L_v ∩ [α, γ)] ∋ f(w). If w ≥ γ: two non-exceptional vertices other than y* get ι∘c, which is proper; y*
  against a non-exceptional vertex: n* against ι[ω] ∌ n*; an exceptional vertex against a non-exceptional one: odd and
  ≠ n* against even or n*; two exceptional: the later one v avoided f′(w).
- *Image.* f′[U ∩ [γ, β)] ⊆ ι[c[U ∩ [γ, β)]] ∪ {n*} ∪ {the value of the ≤ 1 exceptional vertex of U}. ∎

*Proof of Theorem U1 (a).* Induction on β ≤ ℓ_q, for all α ≤ β at once. Write c_{α,β} for the colouring found.
The case α = β is trivial.
- *β = β′ + 1.* Apply Lemma 3.1 with γ = β′, f = c_{α,β′} (finite image on every test, so the hypothesis holds) and
  c ≡ 0 on {β′}.
- *β a limit that is a blank or a mark.* By Fact 2.2(b) no test is cofinal in β. Choose a strictly increasing
  continuous sequence (α_ν : ν < cf β) cofinal in β with α_0 = α such that no α_ν with ν limit is a record or a top:
  if cf β = ω, any ω-sequence (there are no limit ν); if cf β > ω, β is a mark, and we take α_ν (ν ≥ 1) to enumerate a
  closed cofinal subset of type cf β of the club of (L3′) above α. Build c_ν on [α, α_ν): c_0 = ∅; c_{ν+1} from
  Lemma 3.1 with f = c_ν, γ = α_ν, c = c_{α_ν, α_{ν+1}} (induction hypothesis, α_{ν+1} < β); unions at limits. By
  induction every c_ν is proper on the edges inside [α, α_ν) and has finite image on every test: at a successor by
  Lemma 3.1; at a limit ν because every edge lies below some α_{ν′}, and because no test is cofinal in α_ν (it is a
  blank or mark, Fact 2.2(b)), so every U ∩ [α, α_ν) lies in some [α, α_{ν′}). The same argument at β gives c_{α,β}.
- *β a top or a record.* Let T = L_β or x_β, T = {t_ν : ν < ϱ} increasing (ϱ = η or a limit < η). Let ν_0 be least
  with t_{ν_0} ≥ α; put σ_{ν_0} = α and σ_ν = sup_{ν′<ν}(t_{ν′} + 1) for ν_0 < ν ≤ ϱ, so σ_ϱ = β and the intervals
  [σ_ν, t_ν + 1) partition [α, β). *For ν > ν_0, t_ν has no neighbour in [α, σ_ν)*: if t_ν is a top, T ∩ t_ν ≠ ∅,
  so p(t_ν) > sup(T ∩ t_ν) = sup_{ν′<ν} t_{ν′} by (L1), hence L_{t_ν} ⊆ [σ_ν, t_ν). Build c_ν on [α, σ_ν)
  (ν_0 ≤ ν ≤ ϱ), proper inside, with finite image on every test and c_ν(t_{ν′}) = 0 for ν_0 ≤ ν′ < ν: c_{ν_0} = ∅;
  c_{ν+1} from Lemma 3.1 with f = c_ν, γ = σ_ν, c = c_{σ_ν, t_ν+1} (induction hypothesis), y* = t_ν, n* = 0; unions
  at limits. At a limit ν ≤ ϱ, properness is as before. For the image: if U ∩ [α, σ_ν) is bounded in σ_ν it lies in
  an earlier stage; if it is cofinal, then for ν < ϱ, σ_ν is a limit point of T below sup T, hence a record with
  x_{σ_ν} = T ∩ σ_ν (L2), and Fact 2.2(b) gives U ∩ σ_ν = T ∩ σ_ν; for ν = ϱ, Fact 2.2(b) gives U ∩ β = T. Either way
  U ∩ [α, σ_ν) ⊆ {t_{ν′} : ν′ < ν}, whose image is {0}. ∎

*Proof of (b).* Take c = c_{ℓ,ℓ′} from (a) and apply Lemma 3.1 with α = 0, γ = ℓ, β = ℓ′; f is good, so it omits
infinitely many odds on every L_t ∩ ℓ. For a test U, f′[U ∩ ℓ′] = f[U ∩ ℓ] ∪ f′[U ∩ [ℓ, ℓ′)]: the first omits
infinitely many odds, the second is finite. Fix a well-order to make the choices canonical. ∎

*Proof of (c).* Let U′ be a test of q′ at a point y′ ≥ ℓ_q, and X = U′ ∩ ℓ infinite, of order type δ_0 + n (δ_0 a
limit, n < ω). Let β be the supremum of the first δ_0 points of X. Then β ≤ ℓ ≤ ℓ_q ≤ y′, and β ≠ ℓ_q (ℓ_q is 0 or a
successor), so β < ℓ_q ≤ sup U′. By (L2) in q′, β is a record of q′ with x_β = U′ ∩ β; as β < ℓ_q it is a record of
q. So X = x_β ∪ F, F the last n points. Tests of q are tests of q′ with the same intersection with ℓ. ∎

*Where [Elc26] used the false sentence.* Only in the proof of its third local fact. The η-construction uses (c) instead,
and checks every newly created test as stated in (d). Nothing else in [Elc26] §§1, 3 uses the regularity of the
ladder type. The §4 request count (θ^{<θ} = θ) and the §5 ♦_θ scheduling do use regularity; they are replaced in §§5–6
below.

## 4. U2: the column forcing with supports ≤ η

**Definition 4.1.** By recursion on α ≤ Λ define P_α, together with names g_ξ (ξ < Λ) chosen by the bookkeeping of
Lemma 4.7, g_ξ a P_ξ-name for a map λ → ω1. A condition r ∈ P_α is (q_r, I_r, (f^r_ξ)_{ξ∈I_r}) with q_r ∈ Q_η,
I_r ∈ [α]^{≤η}, each f^r_ξ: ℓ_{q_r} → ω good for q_r, such that for each ξ ∈ I_r: r↾ξ := (q_r, I_r ∩ ξ, (f^r_ζ)_{ζ∈I_r∩ξ})
lies in P_ξ and forces

  (C_ξ) for every top y < ℓ_{q_r} and t ∈ L_y: f^r_ξ(t) = f^r_ξ(y) ⇒ g_ξ(t) = g_ξ(y).

r′ ≤ r iff q_{r′} ≤ q_r, I_{r′} ⊇ I_r and f^{r′}_ξ ⊇ f^r_ξ for ξ ∈ I_r. So P_α ⊆ P_β for α ≤ β, and P_0 = Q_η.
This is [Elc26] §3 with supports ≤ η and maps into ω1 only.

**Lemma 4.2 (projections) [PROVED].** Let ξ ≤ α ≤ Λ.
- (i) r ↦ r↾ξ maps P_α into P_ξ and preserves ≤.
- (ii) If r ∈ P_α and p ≤ r↾ξ in P_ξ, let p ⊕ r have graph q_p, support I_p ∪ I_r, the tables of p on I_p, and for
  ζ ∈ I_r ∖ ξ the LF2-extension (Theorem U1(b)) of f^r_ζ from ℓ_{q_r} to ℓ_{q_p}. Then p ⊕ r ∈ P_α, p ⊕ r ≤ r, p ⊕ r ≤ p
  and (p ⊕ r)↾ξ = p.
- (iii) P_ξ is a complete suborder of P_α. For a P_ξ-statement φ and s ∈ P_α: s ⊩_{P_α} φ iff s↾ξ ⊩_{P_ξ} φ.

*Proof.* (i) is immediate from the definition. (ii) By induction on ζ ≤ α we show (p ⊕ r)↾ζ ∈ P_ζ and
(p ⊕ r)↾ζ ≤ r↾ζ. For ζ ≤ ξ, (p ⊕ r)↾ζ = p↾ζ (as I_r ∩ ξ ⊆ I_p). For ζ ∈ I_r ∖ ξ the table f′ is good for q_p (f^r_ζ is
good for q_r, hence for q_p by U1(c), then U1(b)). (C_ζ) on an edge with both ends < ℓ_{q_r}: it is an edge of q_r,
and (p ⊕ r)↾ζ ≤ r↾ζ ⊩ (C_ζ) there. On an edge with an endpoint ≥ ℓ_{q_r}, f′ is proper, so (C_ζ) is vacuous. (iii)
If A ⊆ P_ξ is a maximal antichain and r ∈ P_α, take a ∈ A and p ≤ r↾ξ, a; then p ⊕ r ≤ r, a. The second claim: if
s↾ξ ⊮ φ, some p ≤ s↾ξ forces ¬φ, and p ⊕ s ≤ s, p. ∎

**Lemma 4.3 (density) [PROVED].** For r ∈ P_α, δ < λ and Y ⊆ α with |Y| ≤ η there are r′ ≤ r with
ℓ_{q_{r′}} > δ and Y ⊆ I_{r′}; and r′ ≤ r whose graph has a top y′ with p(y′) ≥ max(δ, ℓ_{q_r}).

*Proof.* Lengthen q_r by Fact 2.2(c) and apply Lemma 4.2(ii) with ξ = 0. To add the indices of Y ∖ I_r, give each of
them, simultaneously, an LF1-colouring of ℓ_{q_r} (Theorem U1(a)): it is proper, hence (C_ξ) holds vacuously, and it
is good (finite image on tests). The new support has size ≤ η. The old columns are unchanged, and r′↾ζ ≤ r↾ζ still
forces (C_ζ). ∎ (Referee fix B: stated for ≤ η indices at once, as it is used in §5.)

**Lemma 4.4 (fusion) [PROVED].** Let δ < λ be a limit and (r_ν : ν < δ) descending in P_Λ, with ℓ_ν = ℓ_{q_{r_ν}}
strictly increasing, such that for every limit ν < δ, r_ν is the fusion of (r_{ν′} : ν′ < ν) in the following sense.
The *fusion* r_δ: ℓ* = sup_ν ℓ_ν; graph = ⋃_ν q_{r_ν} plus the point ℓ*, a blank if cf δ = ω and a mark if cf δ > ω;
support I = ⋃_ν I_{r_ν}; f_ξ = ⋃_ν f^{r_ν}_ξ (over ν with ξ ∈ I_{r_ν}) plus f_ξ(ℓ*) = 0. Then r_δ ∈ P_Λ and
r_δ ≤ r_ν for all ν. Consequently every P_α is < λ-strategically closed, hence < λ-distributive.

*Proof.* ℓ* < λ by regularity of λ; cf ℓ* = cf δ, so the point ℓ* is a blank (cf ω) or a mark (uncountable cf). (L1), (L2) are inherited: every test and every point involved lies below some
ℓ_ν. (L3′) for the mark ℓ*: C = {ℓ*_ν : ν < δ limit}, ℓ*_ν = sup_{ν′<ν} ℓ_{ν′} the point appended at step ν, is club
in ℓ* (a limit of such points is the point of the limit step), and consists of blanks and marks. (In the closure
game, player I's moves need not lengthen; apply the lemma to player II's subsequence.) Tables: each test
lies below some ℓ_ν with ξ ∈ I_{r_ν}, where f_ξ agrees with the good table f^{r_ν}_ξ; ℓ* lies in no test. |I| ≤ |δ|·η
= η. (C_ξ): by induction on ξ, r_δ↾ξ ∈ P_ξ and r_δ↾ξ ≤ r_ν↾ξ; every edge {t, y} has y < ℓ* (ℓ* is not a top), so it
lies in some q_{r_ν} with ξ ∈ I_{r_ν}, and r_ν↾ξ forces (C_ξ) there. The strategy for the second player in the closure
game of length < λ: at successor moves strengthen to a strictly longer length, at limits play the fusion. ∎

**Lemma 4.5 (size, chain condition) [PROVED].** |Q_η| = λ; |P_α| ≤ λ for α < Λ; P_Λ = ⋃_{α<Λ} P_α has size ≤ Λ;
P_Λ is Λ-Knaster.

*Proof.* A condition of Q_η is a length < λ and, at each point, a type and a subset of ℓ of size ≤ η: at most
λ·(λ^η)^η = λ (G1). For α < Λ: supports in [α]^{≤η}, λ^η = λ; tables (2^η)^η = λ. Supports have size ≤ η < cf Λ.
Knaster: given Λ conditions, thin to Λ with one graph q; by the Δ-system lemma (Λ regular, ν^η ≤ λ^η = λ < Λ for
ν < Λ) to a Δ-system with root R; then to one assignment of tables on R ((2^η)^η = λ < Λ choices). For two such r,
r′, the union (q, I_r ∪ I_{r′}, the tables of either) is a condition below both (induction on ξ as in Lemma 4.2). ∎

**Lemma 4.6 (preservation) [PROVED].** P_Λ preserves cardinals, cofinalities and GCH.

*Proof.* < λ-distributivity (Lemma 4.4) adds no sequences of ordinals of length < λ: cardinals ≤ λ, the regularity of
λ and cofinalities < λ are preserved, and so is 2^ν for ν < λ. Λ-cc (Lemma 4.5) preserves cardinals and cofinalities
≥ Λ. Nice names: 2^λ ≤ (Λ^λ)^λ = Λ, and 2^ρ ≤ (Λ^λ)^ρ = 2^ρ for ρ ≥ Λ (G1, G4). ∎

**Lemma 4.7 (bookkeeping: a column for every g) [PROVED; [Elc26] §3].** The names g_ξ can be chosen so that in V[F]
(F P_Λ-generic) every g: λ → ω1 equals g_ξ^F for some ξ. For that ξ, f_ξ := ⋃_{r∈F} f^r_ξ is a total map λ → ω
with (C): t ∈ L_y, f_ξ(t) = f_ξ(y) ⇒ g(t) = g(y). Consequently every subgraph Y of G := ⋃_{r∈F} G_{q_r} with
χ(Y) ≤ ℵ1 is countably chromatic.

*Proof.* For α < Λ a nice P_α-name for a map λ → ω1 is λ maximal antichains of P_α (each of size ≤ λ = |P_α|) with
values: at most ((λ^λ)·ω1)^λ = Λ of them. Fix a bijection π: Λ → Λ × Λ with π(ξ) = (α, γ) ⇒ α ≤ ξ, and at stage ξ
let g_ξ be the γ-th nice P_α-name (in an enumeration fixed at stage α), read as a P_ξ-name by Lemma 4.2(iii). In V[F],
g has a nice P_Λ-name; its antichains have size ≤ λ (Λ-cc), involve ≤ λ conditions of support ≤ η, so lie in some P_α
(α < Λ), where they remain maximal; so the name is some g_ξ. f_ξ is total by Lemma 4.3. If t ∈ L_y and
f_ξ(t) = f_ξ(y), pick r ∈ F with y < ℓ_{q_r}, ξ ∈ I_r: r↾ξ ⊩ (C_ξ), so g(t) = g(y). Last claim: extend a proper
ω1-colouring of Y to g: λ → ω1 ([D] Fact 3.1(a)); on every edge of Y, g differs, so f_ξ differs. ∎

**Lemma 4.8 (the graph) [PROVED].** G has vertex set λ, is triangle-free, and every subgraph on < λ vertices is
countably chromatic.

*Proof.* Vertex set: Lemma 4.3. A triangle lies in some G_{q_r} (Fact 2.2(a)). A set of < λ vertices lies below some
ℓ_{q_r}, r ∈ F; G↾ℓ_{q_r} = G_{q_r} (later tops lie above ℓ_{q_r}), and the LF1-colouring of G_{q_r} in V is proper in
V[F]. ∎

## 5. U5: the classification at step a (the repair by (W))

At step a of the recursion of §8 we are given: a condition r ∈ P_Λ; pairwise disjoint blocks S_c (c < a) of column
indices, S_{<a} = ⋃_{c<a} S_c, with an injection j on S_{<a} such that j[S_c] ⊆ {c} × η (so j[S_{<a}] ⊆ D_a and
j[S_{<a}] ∩ D_b = j[S_{<b}] for b ≤ a); Row's move (z_a, T_a, 𝒲_a); and e_a↾S_{<a} := τ∘z_a∘j, with values in E*.

**Definition 5.1.** A *request at a* is R = (k, W, w) with k < η, W ∈ 𝒲_a and w: W → ω1. For a partial row E (a map
from a set of column indices containing S_{<a} into ω), a *witness for (R, E)* is a top t with h(t) = k,
f_ξ(t) = E(ξ) for ξ ∈ dom E, and g_ξ(t) = w(j(ξ)) for ξ ∈ S_{<a} with j(ξ) ∈ W. B(R, E) is the P_Λ-name for the set
of labels p(t) of such witnesses. (h is the name, fixed in §8, for the colouring to be refuted.)

**Lemma 5.2 (count) [PROVED].** There are at most η requests at a. (Without (W), i.e. with J ranging over
[D_a]^{<η}, there are η^{<η} ≥ η^ω = λ, [R] U5.)

*Proof.* η · Σ_{W∈𝒲_a} ω1^{|W|} ≤ η · η · sup_{ν<η} 2^{ν+ℵ1} = η by (G2). ∎

**The classification** ([Elc26] §4, restricted to these requests). Enumerate the requests as (R_ν : ν < ν_a),
ν_a ≤ η. Build a descending chain (r_ν) with strictly increasing lengths, fusion at limits (Lemma 4.4), and partial
rows E_ν: r_0 = r, E_0 = e_a↾S_{<a}. At slot ν, call an index *fresh* if it is not in S_{<a} ∪ dom E_ν. Ask:

  (∗) are there d (a map from ≤ η fresh indices into {0, 2}), s ≤ r_ν and δ < λ with s ⊩ B(R_ν, E_ν ∪ d) ⊆ δ?

If so, R_ν is *negative* with bound δ_ν = δ: let r_{ν+1} ≤ s be strictly longer and E_{ν+1} = E_ν ∪ d. If not, R_ν is
*positive*: r_{ν+1} ≤ r_ν strictly longer, E_{ν+1} = E_ν. At limits E_ν = ⋃ E_{ν′}. At the end put
S_a = dom E_{ν_a} ∖ S_{<a} (|S_a| ≤ η), extend j injectively to S_a with j[S_a] ⊆ {a} × η, and e_a = E_{ν_a}.
Choose γ_a < λ above every negative bound (≤ η of them; λ regular), and r*_a ≤ r_{ν_a} (Lemma 4.3) with length
> max(γ_a, ℓ(r_{ν_a})) and S_{≤a} ⊆ I_{r*_a}.

**Lemma 5.3 [PROVED].**
- (i) If R_ν is negative, r*_a ⊩ B(R_ν, e_a) ⊆ δ_ν ⊆ γ_a.
- (ii) If R_ν = (k, W, w) is positive, then for every s ≤ r*_a, every set X of ≤ η column indices disjoint from S_{≤a},
  every d′: X → {0, 2} and every δ < λ, there are s′ ≤ s and a top t with p(t) ≥ δ, t < ℓ_{q_{s′}},
  dom e_a ∪ X ⊆ I_{s′}, and s′ ⊩ "t is a witness for (R_ν, e_a ∪ d′)". In particular f^{s′}_ξ(t) = (e_a ∪ d′)(ξ) for
  ξ ∈ S_{≤a} ∪ X, and for ξ ∈ S_{<a} with j(ξ) ∈ W, s′↾ξ ⊩ g_ξ(t) = w(j(ξ)).
- (iii) (Downward closure, [R] Lemma 2.1.) In (ii), t is also a witness for (k, J, w↾J) for every J ⊆ W.

*Proof.* (i) r*_a ≤ s_ν ⊩ B(R_ν, E_ν ∪ d_ν) ⊆ δ_ν, and e_a ⊇ E_ν ∪ d_ν; a witness for more prescriptions is a witness
for fewer, so B(R_ν, e_a) ⊆ B(R_ν, E_ν ∪ d_ν). (ii) Put d = (e_a↾(S_a ∖ dom E_ν)) ∪ d′. Its domain has ≤ η indices,
all fresh at slot ν (the later additions to S_a were fresh when added, X misses S_{≤a} ⊇ dom E_ν), and its values lie
in {0, 2}. Since s ≤ r*_a ≤ r_ν and R_ν is positive, s ⊮ B(R_ν, E_ν ∪ d) ⊆ δ, and E_ν ∪ d = e_a ∪ d′. So some
s₁ ≤ s forces a witness of label ≥ δ; strengthen (Lemma 4.3 and deciding an ordinal) to s′ deciding such a witness t,
with t < ℓ_{q_{s′}} and S_{≤a} ∪ X ⊆ I_{s′}. Then s′ ⊩ f_ξ(t) = f^{s′}_ξ(t), which gives the table values; the g-part
passes to s′↾ξ by Lemma 4.2(iii). (iii) Fewer constraints. ∎

**Lemma 5.4 (the invariant) [PROVED].** Let r⁺ ≤ r*_a and let y be a top with p(y) = γ_a such that r⁺ forces
h(y) = k_a, f_ξ(y) = e_a(ξ) for ξ ∈ S_{≤a}, and g_ξ(y) = u_a(j(ξ)) for ξ ∈ S_{<a}. Then every request
(k_a, W, u_a↾W), W ∈ 𝒲_a, is positive.

*Proof.* It is some R_ν. If it were negative, r⁺ ≤ r*_a would force B(R_ν, e_a) ⊆ γ_a by Lemma 5.3(i), while y is
forced to be a witness for (R_ν, e_a) with label γ_a. ∎

*Why (W) is the right repair.* The trial at a later step a′ needs positivity exactly for (k_a, J_{aa′}, u_a↾J_{aa′}),
and J_{aa′} is known only at step a′. Lemma 5.3(iii) turns positivity of (k_a, W, u_a↾W) into positivity for every
J ⊆ W, and the non-faultiness of Row's move at a′ gives J_{aa′} ⊆ W for some W ∈ 𝒲_a. Some such commitment is
needed: cf([η]^{<η}, ⊆) > η (given A_ι ∈ [η]^{<η}, ι < η, pick x_n ∉ ⋃{A_ι : ι < μ_n, |A_ι| ≤ μ_n}; then
{x_n : n < ω} lies in no A_ι), so no family of η windows fixed in advance covers all small sets.

## 6. U3: the trial at step a, scheduled by phases

**Invariant.** (Inv_b): (k_b, u_b) is stored, and every request (k_b, W, u_b↾W), W ∈ 𝒲_b, was positive at step b.

**Lemma 6.1 (the trial) [PROVED].** Assume r_0 ⊩ "h: λ → η is a proper colouring of G"; for every b ≤ a the
classification of §5 has been run at step b, giving S_b, e_b, γ_b and r*_b, with the base conditions descending
(r*_a ≤ r*_b ≤ r_0 for b < a); (Inv_b) holds for all b < a; and Row's move at a is not faulty. Then there are k_a < η and
u_a: D_a → ω1 such that (Inv_a) holds and no targeted dangerous (b, a) is a match.

*Proof.*

**Data.** Let B = {b ∈ T_a : |J_ba| < η}. For b ∈ B fix W_b ∈ 𝒲_b with J_ba ⊆ W_b (not faulty), and R_b =
(k_b, W_b, u_b↾W_b), positive at step b. Put T_b = {ξ ∈ S_{<b} : j(ξ) ∈ J_ba}; |T_b| ≤ |J_ba| < η.

*Claim 6.2. For ξ ∈ S_{≤b}: e_a(ξ) = e_b(ξ) iff ξ ∈ T_b.* For ξ ∈ S_{<b}, e_a(ξ) = τz_a(j(ξ)) and e_b(ξ) = τz_b(j(ξ)),
with j(ξ) ∈ D_b; τ is injective. For ξ ∈ S_b, e_b(ξ) ∈ {0, 2} and e_a(ξ) ∈ E*.

**Phases.** |B| ≤ |a| ≤ η and |S_{<a}| ≤ η. Write B = ⋃_n B_n (disjoint) and S_{<a} = ⋃_n E_n with |B_n|, |E_n| ≤ μ_n
and |T_b| ≤ μ_n for b ∈ B_n (enumerate B as (b_γ : γ < |B|) and put b_γ in B_n for the least n with γ < μ_n and
|T_{b_γ}| ≤ μ_n). Let V_n = ⋃_{m≤n}(E_m ∪ ⋃_{b∈B_m} T_b): increasing, |V_n| ≤ μ_n, ⋃_n V_n = S_{<a}. Let
Π_n = {(σ, b) : σ: V_n → ω1, b ∈ B_n, σ(ξ) = u_b(j(ξ)) for all ξ ∈ T_b}; |Π_n| ≤ ω1^{μ_n}·μ_n = μ_n⁺ (G3). The
ladder steps i < η are split into the phases Φ_n = [μ_{n−1}⁺, μ_n⁺) (μ_{−1}⁺ := 0), of order type μ_n⁺; every
phase boundary μ_n⁺ is a limit ordinal and sup_n μ_n⁺ = η. Fix maps π_n: Φ_n → Π_n ∪ {void} covering Π_n. A step
i ∈ Φ_n is *selected*, with π_n(i) = (σ_i, b_i), or *unused*. Write n(i) for the phase of i and H_i for the set of
*histories at i*, the maps V_{n(i)} → ω1. (This replaces ♦_θ of [Elc26] §5. At a regular θ one would need θ phases of
length θ; at cofinality ω there are ω phases, each of length < η.)

**The construction.** For i ≤ η we build a common graph q^i and support I^i (|I^i| ≤ η) and conditions r^i_σ
(σ ∈ H_i, i < η) with graph q^i and support I^i, and tops t_i (i < η), such that:
- (T1) r^0_σ = r*_a; for i′ < i and σ ∈ H_i, r^i_σ ≤ r^{i′}_{σ↾V_{n(i′)}};
- (T2) (dependency invariant) for ξ ∈ I^i, the table f^{r^i_σ}_ξ depends only on σ↾(V_{n(i)} ∩ (ξ + 1));
- (T3) ℓ(q^i) ≤ p(t_i) and t_i < ℓ(q^{i+1}); L_{t_i} ∩ ℓ(q^i) = ∅.

*Successor step i → i + 1, i ∈ Φ_n.* Let ℓ = ℓ(q^i). Note i + 1 ∈ Φ_n, so H_{i+1} = H_i.
- *Selected, π_n(i) = (σ_sel, b).* σ_sel ∈ H_i and r^i_{σ_sel} ≤ r*_a ≤ r*_b. Apply Lemma 5.3(ii) at step b to R_b
  with s = r^i_{σ_sel}, X = I^i ∖ S_{≤b}, d′(ξ) ∈ {0, 2} ∖ {e_a(ξ)} (ξ ∈ X; if ξ ∉ S_{≤a} take 0), δ = ℓ. This gives
  s_i := s′ and a top t_i with p(t_i) ≥ ℓ, s_i ⊩ h(t_i) = k_b, f^{s_i}_ξ(t_i) = e_b(ξ) for ξ ∈ S_{≤b} and = d′(ξ) for
  ξ ∈ X, and, by (iii), s_i↾ξ ⊩ g_ξ(t_i) = u_b(j(ξ)) for ξ ∈ T_b. Put q^{i+1} = q_{s_i}, I^{i+1} = I_{s_i},
  r^{i+1}_{σ_sel} = s_i. For σ ≠ σ_sel let ζ = min{ξ ∈ V_n : σ(ξ) ≠ σ_sel(ξ)} and let r^{i+1}_σ have graph q_{s_i},
  support I_{s_i}, the tables of s_i at ξ < ζ, and at ξ ≥ ζ the LF2-extension (Theorem U1(b), fixed choice function)
  of its own table f^{r^i_σ}_ξ (of ∅ if ξ ∉ I^i) to ℓ(q_{s_i}), with prescribed value 1 at t_i. This is allowed: t_i
  has no neighbour below ℓ, since L_{t_i} ⊆ (p(t_i), t_i).
- *Unused.* Take q^{i+1} ≤ q^i with a new top t_i, p(t_i) ≥ ℓ (Fact 2.2(c)), I^{i+1} = I^i, and r^{i+1}_σ = the
  LF2-extensions of the tables of r^i_σ with value 1 at t_i.

*Claim 6.3. The r^{i+1}_σ are conditions, (T1)–(T3) hold.* For σ_sel and for unused steps this is Lemma 5.3(ii), resp.
Lemma 4.2(ii). For σ ≠ σ_sel we show by induction on ξ that r^{i+1}_σ↾ξ ∈ P_ξ and r^{i+1}_σ↾ξ ≤ r^i_σ↾ξ. For ξ ≤ ζ,
r^{i+1}_σ↾ξ = s_i↾ξ ≤ r^i_{σ_sel}↾ξ = r^i_σ↾ξ, the last equality by (T2) at i (σ and σ_sel agree on V_n ∩ (ξ′ + 1)
for every ξ′ < ζ). For ξ ∈ I_{s_i} ∖ ζ the table is good (U1(b)); (C_ξ) holds on edges below ℓ because
r^{i+1}_σ↾ξ ≤ r^i_σ↾ξ (if ξ ∈ I^i), and vacuously on edges with an endpoint ≥ ℓ (the extension is proper there; for
ξ ∉ I^i the whole table is proper). (T2): for ξ ∈ I^{i+1}, "ξ < ζ" holds iff σ and σ_sel agree on V_n ∩ (ξ + 1); in
that case the table is f^{s_i}_ξ, otherwise it is a fixed function of f^{r^i_σ}_ξ, q^{i+1} and t_i. (T3) by
construction.

*Claim 6.6 (values at t_i). For ξ ∈ I^i and every σ ∈ H_i, f^{r^{i+1}_σ}_ξ(t_i) is even or 1.* Selected: at σ_sel and at
ξ < ζ the value is e_b(ξ) ∈ E* ∪ {0, 2} or d′(ξ) ∈ {0, 2}; at ξ ≥ ζ it is 1. Unused: 1. These values persist, since
tables only grow along histories.

*Limit step i ≤ η.* By (T1) and (T3), β_i := sup_{i′<i} ℓ(q^{i′}) = sup_{i′<i} t_{i′}. For σ ∈ H_i (i < η) the
sequence (r^{i′}_{σ↾V_{n(i′)}} : i′ < i) is descending with the common graphs q^{i′}.
- If i < η: q^i = ⋃_{i′<i} q^{i′} plus the point β_i as a record with x_{β_i} = X_i := {t_{i′} : i′ < i}; I^i =
  ⋃ I^{i′}; r^i_σ = the union tables plus 0 at β_i.
- If i = η: q^η = ⋃ q^{i′} plus y := β_η as a top with p(y) = γ_a and L_y = X_η. For a full history v: S_{<a} → ω1 and
  ξ ∈ I^η let F^v_ξ = ⋃_{i<η} f^{r^i_{v↾V_{n(i)}}}_ξ, a table on y. By (T2), F^v_ξ depends only on
  v↾(S_{<a} ∩ (ξ + 1)).

*Claim 6.4 (legality).* (L1) for X_i: for i′ < i with X_i ∩ t_{i′} ≠ ∅, sup(X_i ∩ t_{i′}) = sup_{i″<i′} t_{i″} <
ℓ(q^{i′}) ≤ p(t_{i′}) (T3). (L2) for X_i: its limit points below its sup are the β_{i′} (i′ < i limit), records of
q^{i′} with x_{β_{i′}} = X_i ∩ β_{i′}. x_{β_i} has limit type i < η; L_y has type η, cf y = ω, and
p(y) = γ_a < ℓ(q^0) ≤ p(t_0) < min L_y, since ℓ(r*_a) > γ_a. Old tests and (L3′) are untouched; y lies in no test.

*Claim 6.5 (omission on X_i, the direct check replacing the false sentence).* For every limit i ≤ η, every history
(σ ∈ H_i, or a full history v if i = η) and every ξ ∈ I^i, the union table omits infinitely many odd numbers on X_i.
If ξ ∈ I^0, every value on X_i is even or 1 (Claim 6.6). Otherwise ξ first appears at some step m + 1 (ξ ∈ I^{m+1} ∖
I^m; at limits supports are unions), m < i; write m = δ + k with δ = 0 or a limit and k < ω. The table of ξ at step
m + 1 is good for q^{m+1}, which contains the record x_{β_δ} = X_δ when δ > 0, so it omits infinitely many odds on X_δ;
the k + 1 values at t_δ, …, t_m are arbitrary; at t_{i′} with m < i′ < i the values are even or 1 (Claim 6.6). So the
odd values used on X_i are those used on X_δ, plus ≤ k + 2 more. ∎ Hence for i < η every r^i_σ is good; each (C_ξ)
concerns edges below some ℓ(q^{i′}) (β_i carries no edge), so r^i_σ ∈ P_Λ and (T1), (T2) hold, exactly as in Lemma
4.4. (This is the η-form of [Elc26] §5 "Limits"; no regularity is used.)

*Claim 6.7 (coincidences).* Let v be a full history, i < η, ξ ∈ S_{≤a}, and F^v_ξ(t_i) = e_a(ξ). Then i is selected,
ξ ∈ T_{b_i}, v(ξ) = u_{b_i}(j(ξ)), and r^{i+1}_{v↾V_{n(i)}}↾ξ = s_i↾ξ ⊩ g_ξ(t_i) = u_{b_i}(j(ξ)).
*Proof.* ξ ∈ S_{≤a} ⊆ I^0. At an unused step, or at ξ ≥ ζ, the value is 1, which is not in E* ∪ {0, 2}. Otherwise
(σ := v↾V_{n(i)} equals σ_i, or ξ < ζ) the value is f^{s_i}_ξ(t_i): d′(ξ) ≠ e_a(ξ) if ξ ∈ X, and e_{b_i}(ξ) if
ξ ∈ S_{≤b_i}. So ξ ∈ S_{≤b_i} and e_{b_i}(ξ) = e_a(ξ), i.e. ξ ∈ T_{b_i} (Claim 6.2). Then ξ ∈ V_{n(i)}, and σ agrees
with σ_i at ξ (σ = σ_i, or ξ < ζ), so v(ξ) = σ_i(ξ) = u_{b_i}(j(ξ)) as (σ_i, b_i) ∈ Π_{n(i)}. ∎

**Realising the answers** (U2; [Elc26] §5). Enumerate I^η increasingly as (ξ_κ : κ < κ*), κ* < λ. We choose the
values v(ξ) (ξ ∈ S_{<a}) in this order and a descending sequence (p_κ) with strictly increasing lengths, fusion at
limits, p_κ ∈ P_{ξ_κ}, satisfying:

  (R_κ) p_κ ≤ r^i_σ↾ξ_κ for every i < η and every σ ∈ H_i with σ(ξ) = v(ξ) for all ξ ∈ V_{n(i)} ∩ ξ_κ, and p_κ has
  graph ⊇ q^η.

p_0 = q^η ∈ P_0 satisfies (R_0). At κ: if ξ_κ ∈ S_{<a}, choose p′ ≤ p_κ in P_{ξ_κ} deciding g_{ξ_κ}(y) and let
v(ξ_κ) be the decided value; otherwise p′ = p_κ. Now F^v_{ξ_κ} is determined. Let c_{ξ_κ} = e_a(ξ_κ) if ξ_κ ∈ S_{≤a},
and otherwise the least odd number not in F^v_{ξ_κ}[L_y] (Claim 6.5). Let p_{κ+1} be p′ plus the column ξ_κ with table
F^v_{ξ_κ} ∪ {(y, c_{ξ_κ})}, LF2-extended properly over [y + 1, ℓ(q_{p′})), then lengthened.

*Claim 6.8. p_{κ+1} ∈ P_{ξ_κ+1} and (R_{κ+1}) holds.* The table is good: on [0, y] it is good for q^η (Claim 6.5 on
L_y; all other tests of q^η are inherited), hence for q_{p′} by U1(c), and LF2 keeps it good. (C_{ξ_κ}) under p′:
- an edge below y lies in some q^i with ξ_κ ∈ I^i; with σ = v↾V_{n(i)} (consistent with v), p′ ≤ p_κ ≤ r^i_σ↾ξ_κ,
  which forces (C_{ξ_κ}) there (the tables agree, by (T2));
- an edge {t_i, y}: if ξ_κ ∉ S_{≤a}, c_{ξ_κ} ∉ F^v_{ξ_κ}[L_y], so there is no equality. If ξ_κ ∈ S_{≤a} and
  F^v_{ξ_κ}(t_i) = e_a(ξ_κ), Claim 6.7 gives ξ_κ ∈ S_{<a} and p′ ≤ r^{i+1}_{v↾V_{n(i)}}↾ξ_κ = s_i↾ξ_κ ⊩
  g_{ξ_κ}(t_i) = u_{b_i}(j(ξ_κ)) = v(ξ_κ), while p′ ⊩ g_{ξ_κ}(y) = v(ξ_κ);
- edges with an endpoint > y: the extension is proper.
(R_{κ+1}): below ξ_κ by p′ ≤ p_κ; at ξ_κ because F^v_{ξ_κ} ⊇ f^{r^i_σ}_{ξ_κ} for every σ consistent with v up to ξ_κ
(T2). At limits κ, Lemma 4.4 (the chain lies in P_Λ; the fusion's support lies below sup ξ_κ). ∎

Let p* be the fusion at κ*. It extends every r^i_{v↾V_{n(i)}} (all of I^η is processed), in particular r*_a = r^0 and
every s_i with σ_i = v↾V_{n(i)}. Put u_a(j(ξ)) = v(ξ) for ξ ∈ S_{<a} and u_a = 0 elsewhere on D_a; choose p** ≤ p*
deciding h(y) = k_a.

*(Inv_a).* p** ≤ r*_a forces h(y) = k_a, f_ξ(y) = c_ξ = e_a(ξ) for ξ ∈ S_{≤a}, g_ξ(y) = v(ξ) = u_a(j(ξ)) for
ξ ∈ S_{<a}, and p(y) = γ_a. Lemma 5.4 applies.

*No match.* Let b ∈ B with k_b = k_a and u_b↾J_ba = u_a↾J_ba; say b ∈ B_n and σ = v↾V_n. For ξ ∈ T_b, j(ξ) ∈ J_ba, so
σ(ξ) = v(ξ) = u_a(j(ξ)) = u_b(j(ξ)): (σ, b) ∈ Π_n. Let i ∈ Φ_n with π_n(i) = (σ, b). Then r^{i+1}_σ = s_i ⊩ h(t_i) =
k_b, and p** ≤ s_i. So p** ⊩ h(t_i) = k_a = h(y), with {t_i, y} an edge of G and p** ≤ r_0: a contradiction. ∎

*Remark (what the phases need).* Only: |V_n| ≤ μ_n < η, |Π_n| ≤ μ_n⁺ ≤ |Φ_n|, and ω phases filling a ladder of type η.
No ♦, no regularity. Every set here (B_n, T_b, V_n, Π_n) is computed at step a from Row's move and the earlier data.

## 7. U4: [Elc26] Theorem B re-checked, and its hypotheses at a singular successor

**Re-check (third-party result).** Scope of the label: [Elc26] §§1, 3–5 are **PROVED** here in the η-form written
out in §§2–6 (the regular-θ form is the same argument with ♦_θ in place of phases). [Elc26] §2 (the forcing R, the
Engelking–Karłowicz codes, (M)) and §1's auxiliary graph H were **re-read, no error found, not written out here and
not used** by Theorems 7.1 and 8.1. I re-derived [Elc26] §§1–5 at a regular uncountable θ
(GCH) line by line: the graph order and local facts (§1; at θ the false sentence
of §3 above is true, because a countable set of first occurrences on a ladder of regular uncountable type is bounded);
the limit rule, size and chain condition (§§1, 3); the forcing R, the Engelking–Karłowicz classes and codes, and the
proof of (M) from χ(H) = λ (§2); the projections, bookkeeping and columns (§3); the classification and robust
positivity (§4; the strong form follows literally from the negation of the slot test, as in Lemma 5.3(ii)); the trial
(§5: histories, ♦_θ selection, copying with the dependency invariant, Limits, realising the answers, the final
contradiction). **I found no error.** This agrees with the earlier blind review (`p1175full/review/REVIEW-ELC.md`).
Wording points, none affecting correctness: (i) §5 "fixed choices depending only on the old table, graph and t_i"
also depends on whether the history agrees with the selected one through ξ (as the next sentence says); (ii) §4's
"there are at most θ requests" uses θ^{<θ} = θ twice (for J and for w); (iii) the ♦_θ step of §5 also uses the
regularity of θ ("the labels of T_b are bounded").

**Which hypotheses each step uses, and what replaces it at η⁺ (η singular, cf η = ω).**

| [Elc26] | uses at regular θ | at η (this file) |
|---|---|---|
| §1 graph order | tops of cf θ, ladders of type θ | tops of cf ω, ladders of type η, (L3′) (§2) |
| §1 local facts | "whole ladder witnessed on a prefix" (θ > ω regular) | Theorem U1: not needed; all tests checked directly |
| §1 limit rule, size, cc | GCH, λ^{<λ} = λ | same (Lemmas 4.4, 4.5); cf of limits < η since η singular |
| §1 χ(H) = λ, §2 (R, EK codes, (M), ♦_θ) | θ^{<θ} = θ, < θ-closure, λ ≤ 2^θ, χ(H) > θ | **not used**: replaced by Row's winning strategy in 𝔊^{T,W}_η |
| §3 columns | supports ≤ θ, maps into θ, λ^θ = λ | supports ≤ η, maps into ω1 only, λ^η = λ (Lemmas 4.2–4.7) |
| §4 requests | θ^{<θ} = θ requests | ≤ η requests, by (W) and η strong limit (Lemmas 5.2–5.4) |
| §5 scheduling | ♦_θ, θ^{<θ} = θ, regularity | phases (Lemma 6.1), GCH (G3) |
| §5 Limits, realising answers | direct omission check; fusion of length < λ | same (Claims 6.5, 6.8) |

**The exact hypotheses of the η-version (Theorem 7.1).** V ⊨ ZFC + GCH; η singular with cf η = ω; Row has a
winning strategy in 𝔊^{T,W}_η (Definition 1.1) in V. Nothing else: no ♦, no (M), no auxiliary graph, no □ and no
large cardinals. The conclusion is weaker than (S) of [Elc26]: (S) itself is impossible at a singular width
([D] Cor 7.2), and replies in ω1 give only (S_{ℵ1}) below.

**Theorem 7.1 (η-version of [Elc26] Theorem B) [PROVED].** Under these hypotheses P_Λ forces χ(G) = λ.

*Proof.* Suppose r_0 ⊩ "h: λ → η is a proper colouring of G". Fix Row's winning strategy Σ. By recursion on a < λ,
in V, build: the chain consisting of the classification conditions of each step followed by r*_a, with strictly
increasing lengths and the fusion of Lemma 4.4 at every limit of the chain (every initial part has length < λ); the
blocks S_a with j; Row's moves (z_a, T_a, 𝒲_a) = Σ(earlier moves); Opponent's moves (k_a, u_a).
- At step a, let r be r_0 (a = 0), r*_{a−1}, or the fusion of the chain so far (a limit).
- Row's move at a is not faulty: otherwise the play so far, which has had no match, is lost by Σ.
- Run §5 from r to get S_a, e_a, γ_a, r*_a ≤ r ≤ r_0.
- Run Lemma 6.1 to get (k_a, u_a) with (Inv_a) and no match at a. The trial's conditions are discarded.
- Bookkeeping (referee fix C): the global chain is descending with strictly increasing lengths (r*_a is chosen longer
  than r_{ν_a}); a fusion taken at a limit slot inside one step's classification is the fusion of the whole chain so
  far, since the chain is descending; so every limit member of the global chain is a fusion, as Lemma 4.4 requires,
  and the hypotheses of Lemma 6.1 (descending base conditions, the data of §5 at every b ≤ a) hold at each step.
After λ steps this is a play according to Σ with no faulty move and no match, so Opponent wins it: a contradiction.
So no condition forces a proper η-colouring, and χ(G) ≥ λ = |G|. ∎

## 8. The conditional theorem

**Theorem 8.1 [PROVED].** Let V ⊨ ZFC + GCH and η = ℵ_ω (more generally, any singular η with cf η = ω), λ = η⁺.
Assume that in V Row has a winning strategy in the game 𝔊^{T,W}_η of Definition 1.1 (rows z_a: a × η → ω, targets
T_a ⊆ a, window commitments 𝒲_a ⊆ [a × η]^{<η} of size ≤ η; Opponent: labels k_a < η, replies u_a: a × η → ω1).
Then there is a forcing P ∈ V (P = P_Λ of §4: < λ-strategically closed, λ⁺-Knaster, of size ≤ λ⁺) such that in V[F]:
- cardinals, cofinalities and GCH are those of V;
- there is a triangle-free graph G on λ = ℵ_{ω+1} with χ(G) = ℵ_{ω+1};
- every subgraph of G with χ ≤ ℵ1 is countably chromatic, and every subgraph on ≤ ℵ_ω vertices is countably
  chromatic.
Hence G has **no subgraph at all (triangle-free or not) of chromatic number exactly ℵ1**: G is a killer of ℵ_{ω+1},
and in V[F], ℵ_{ω+1} is not a witness for κ = ℵ1 in #1175.

*Proof.* Lemma 4.6 (preservation), Lemma 4.8 (triangle-free, small subgraphs), Theorem 7.1 (χ(G) = λ), Lemma 4.7
(every subgraph with χ ≤ ℵ1 is countably chromatic). If Y ⊆ G had χ(Y) = ℵ1, Lemma 4.7 would give χ(Y) ≤ ℵ0. ∎

*Assembly from U1–U5.* U1 = Theorem U1 (used in Lemmas 4.2–4.4, 4.8 and Claims 6.3, 6.5, 6.8); U2 = Lemmas 4.2–4.8
and Claim 6.8; U3 = Lemma 6.1; U5 = §5; U4 = §7 (only its §§1, 3–5 are used, in the η-form above, and the proof
of Theorem 7.1 is self-contained here).

*What is and is not assumed.* □_{ℵ_ω} is not a hypothesis of Theorem 8.1. It is needed (together with the model
L[K][G_P]) only to produce the candidate strategy: the H-realisation rows, which win the label layer with targets and
(W) (§9). If V is a forcing extension of L preserving cardinals and GCH (such as L[K][G_P], by [R] and LABEL.md;
not re-checked here), so is V[F], and the consistency of "ℵ_{ω+1} is not a witness for ℵ1" would follow from
Con(ZFC).

**Corollary 8.3 (fixed rows) [PROVED].** The hypothesis of Theorem 8.1 holds if there are fixed rows z_a, targets
T_a and commitments 𝒲_a (a < λ) in V such that every targeted dangerous (b, a) has J_ba ⊆ W for some W ∈ 𝒲_b, and
every assignment a ↦ (k_a < η, u_a: D_a → ω1) has a targeted match. (Row plays them non-adaptively; no move is
faulty.) By [R] Lemma 3.1 the second clause is a statement about ℵ1-colourings of coordinate graphs.

**Remark 8.2 (cofinality) [SKETCH].** Nothing in §§2–7 uses cf η = ω except in the phase indexing and in "tops have
cofinality cf η". With phases indexed by ν < cf η (unions of V_ν at limit phases) the same proof seems to work for
every singular η under GCH; the game itself does not depend on cf η. Not checked, and not needed here.

## 9. (W) for the H-realisation rows

Setting ([R] §0, Remark 1.1): V = L[K][G_P], η = ℵ_ω, GCH and □_{ℵ_ω} hold; ρ is Todorcevic's function and ρ̄ its
variant ([S] §4, LIT-ρ); Φ: λ → ω^η is the map of [S] Theorem B for the graph H of LABEL.md (η = ⊔_j P_j with
P_j ≅ ω_j, Φ(v) = ⊔_j R_j(v)); ψ_b (b < λ) are the injections of [E] Lemma 8.2; Row plays z_a(c, ξ) =
⟨Φ_a(ψ_a(c)), Φ_a(ξ)⟩ (a ≥ 1) with T_a = {b < a : {b, a} ∈ H}.

**Proposition 9.1 [PROVED modulo [S] Theorem B (its construction and its proof, LIT-ρ, hypothesis (A) for H by LABEL.md Lemma 1.1) and [E] Lemma 8.2 (the
ρ-characterisation)].** For every b there is 𝒲_b ⊆ [D_b]^{<η} with |𝒲_b| ≤ η, depending only on b, such that every
H-edge b < a has J_ba ⊆ W for some W ∈ 𝒲_b. So these rows never make a faulty move, whatever Opponent does.

*Proof.* Fix b, and let r, r̄ < η range over the possible values of ρ(b, a) and ρ̄(b, a); let i = i(r̄) ≥ 1 be least
with r̄ < ω_i (equivalently ρ(b, a) < ω_i, [S] §4). With the notation of [S] Theorem B (h^{(j)} = ht_{j−1}(b),
ξ^b_ζ the ζ-th element of pred_{j−1}(b) ∪ {b}, e^{j−1}_b its injection into P_{j−1}) define W_j = W_j(b, r̄) ⊆ P_j:
- W_j = P_j for j ≤ i;
- for j > i: W_j = {h^{(j)}} ∪ {ζ < h^{(j)} : ρ̄(ξ^b_ζ, b) ≤ r̄} ∪ {ζ < h^{(j)} : e^{j−1}_b(ξ^b_ζ) ∈ W_{j−1}}.

By induction |W_j| ≤ ℵ_i (|P_{≤i}| = ℵ_i; the second set has size ≤ |r̄| + ℵ0 by LIT-ρ (a); e^{j−1}_b is injective).
Let W(b, r̄) = ⋃_j W_j, of size ≤ ℵ_i < η. Let a > b be an H-edge with ρ̄(b, a) = r̄ and A = agree(Φ_a, Φ_b).
- *A ⊆ W(b, r̄).* By induction on j, A ∩ P_j ⊆ W_j. For j ≤ i trivially. For j > i, the proof of [S] Theorem B
  (with u = b, v = a) shows that an agreement ζ ∈ P_j has ζ ≤ h^{(j)}, and that ζ < h^{(j)} is either in
  Inc = {ξ < b : ρ̄(ξ, b) ≤ ρ̄(b, a)} (as ξ^b_ζ) or coherent, in which case e^{j−1}_b(ξ^b_ζ) ∈ A ∩ P_{j−1} ⊆ W_{j−1}.
- *The first coordinate.* By [E] Lemma 8.2, Δ = {c < b : ψ_a(c) ≠ ψ_b(c)} ⊆ Δ′(b, r) := {c < b : ρ(c, b) ≤ r} with
  r = ρ(b, a), and |Δ′(b, r)| ≤ |r| + ℵ0 < η. If (c, ξ) ∈ J_ba then ξ ∈ A, and if moreover c ∉ Δ, then ψ_b(c) ∈ A.
So J_ba ⊆ W*(b, r, r̄) := (Δ′(b, r) ∪ ψ_b⁻¹[W(b, r̄)]) × W(b, r̄) ⊆ D_b, of size < η (ψ_b is injective). Put
𝒲_b = {W*(b, r, r̄) : r, r̄ < η}. ∎

This replaces [R]'s SKETCH (a count of potential windows, ℵ_{i+1} at level i) by a covering, which is all the game
needs. With [R] Remark 1.1: **in L[K][G_P] the H-realisation rows, with targets and (W), beat every Opponent whose
replies are constant within each row.** Whether they beat every Opponent is (Q3*).

## 10. What remains open

- **(Q3*)**, the reply layer: does some Row strategy (e.g. the H-realisation rows) win 𝔊^{T,W}_{ℵ_ω} against all
  replies, in L[K][G_P] or any GCH model? By Theorem 8.1 a "yes" gives the consistency (relative to ZFC, via L[K][G_P])
  of a killer of ℵ_{ω+1}. [R] §3 records why [Elc26]'s own code step cannot supply it (Cor 3.4) and the necessary
  condition (K_C) (Remark 3.8).
- Theorem 8.1 gives one failing successor, ℵ_{ω+1}, in one model. It does not by itself refute #1175 at κ = ℵ1
  ([R] §5, "What it does not give").

## 11. Referee record

**Blind referee, 1 Jan 2027 (Claude Opus 5.5, read-only, no web; given the file paths, the list of PROVED items and
seven attack points, not the derivation).** It re-derived every PROVED item and found **no counterexample and no
broken step**. Verdicts: Fact 2.2, Lemma 3.1, Theorem U1 (a)–(d), Lemmas 4.2, 4.4–4.8, 5.2–5.4, Theorem 8.1:
**HOLDS**; Proposition 9.1: **HOLDS** modulo [S] Theorem B (including hypothesis (A) for H) and [E] Lemma 8.2;
Lemma 6.1 with Claims 6.2–6.8 and the realising recursion: **proof HOLDS**, statement FIXABLE; Lemma 4.3, Theorem 7.1,
§7: FIXABLE. It confirmed that (L3′) is needed and is preserved by every operation used. Fixes, all applied above:
- A. Lemma 6.1 used r*_a ≤ r*_b and the step-b data without stating them: added to its hypotheses.
- B. Lemma 4.3 was stated for one index but used for ≤ η at once: restated for a set Y of ≤ η indices.
- C. r*_a must be longer than r_{ν_a} (strict lengths for Lemma 4.4); one sentence in Theorem 7.1 on why every limit
  member of the global chain is a fusion; the closure-game remark in Lemma 4.4; the unneeded "< η" step removed.
- D. The §7 label covered [Elc26] §2 and H, which are not written out here: relabelled ("re-read, no error found, not
  used"), also in §0; the sentence in §3 claiming no other use of regularity in §§1, 3–5 corrected (§4's count and
  §5's ♦_θ use it).
- It also noted that the Con(ZFC) sentence of §8 rests on [R]'s description of L[K][G_P] (now said explicitly).
Added after the review, not refereed (immediate): Corollary 8.3.
