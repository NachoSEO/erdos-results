# LABEL: χ(N_{ℵ_ω}) = ℵ_{ω+1} in the model L[K] of NOTK

Labels: PROVED (complete argument, self-checked), SKETCH, HOPE, LIT. Notation as in p1175N2: SINGULAR §4–5
(ρ, lev, <_i, ht_i, h_v, Claim 4.0, Theorem B, Corollary 5.2), RAISING (P, Transfer Lemma, Lemma 2.1),
ALIGN §1 (F1, F2, F3), NOTK §7 (Q, L[K], Lemmas 7.1–7.4) and NOTK §8 (F1_m, CS_m). All of these are refereed there.

**Main claim (Theorem D).** In the cardinal-, cofinality- and GCH-preserving extension L[K] of L built in NOTK
§7.1 (the *same* model, no new forcing), χ(N_{ℵ_ω}) = ℵ_{ω+1}.
**Status: PROVED modulo LIT-ρ and LHR `lemma1` (the inputs of NOTK); blind referee (§6): correct, wording fixes applied.**

By p1175d Thm 8.6 this is strictly more than ¬(K): ¬(K) is χ(N_{ℵ_ω}) ≥ ℵ_ω, and Row's label-layer win
(p1175e Cor 8.3(a)) needs χ(N_{ℵ_ω}) > ℵ_ω. Consequences are in §5.

Conventions. η = ℵ_ω. Blocks of ordinals below ℵ_ω: B_0 = [0, ω_1) and B_n = [ω_n, ω_{n+1}) for n ≥ 1; b(ζ) is
the n with ζ ∈ B_n. I_n = {i ≥ 1 : i > n} (so I_0 = {i ≥ 1}). For colours we write ω_0 = ω, so "level n colours"
are the ordinals < ω_n, a set of size ℵ_n. For t, f ∈ ∏_{i∈I_n} ω_{i+1}, t ≥ f is pointwise on I_n. A set
A ⊆ ∏_{i∈I_n} ω_{i+1} is *large-min-C cofinal (on I_n)* if for every f there is t ∈ A with t ≥ f and
min C^{(i)}_{t(i)} > f(i) for all i ∈ I_n (NOTK 7.2). G^{(i)} = G(C⃗^{(i)}) is the LHR graph of the Q_i-generic
C-sequence, N^{(i)}_δ = {β ∈ C^{(i)}_δ : min C^{(i)}_β > sup(C^{(i)}_δ ∩ β) ≥ min C^{(i)}_δ} (NOTK 7.1).

## 0. The idea in one paragraph

NOTK proves χ(H^{(m)}) > ℵ_m one m at a time: a top of cofinality ω_m captures the ≤ ℵ_m colours of a stable cone.
An ℵ_ω-colouring has ℵ_ω colours, and no ρ-tree T_i has chains long enough to stabilise them all at once. We split
the colours into levels (level n = colours < ω_n), stabilise level n along T_{n+1}, and do this for all n **first**,
on an ω-staircase of stable triples (Lemma 4.2). The ω-limit α_0 of the staircase lies in every stable cone, and
all min-C thresholds are then known. Only then we build **one diagonal top** α: its □-ladder has order type ℵ_ω, and
its n-th block of ω_{n+1} steps captures the level-n colours. The n-th block gives edges of level ≥ n+1, which need
G^{(i)}-adjacency only at coordinates i > n, and those are supplied by a *diagonal* capture principle SCP_ω (§3): the
height χ(i) = h_α(i) has cofinality ω_i, and its LHR-ladder collects captures from blocks 0, …, i−1. Whatever
colour α gets, it lies in some level n, hence in the stable set U*_n, hence it was captured in block n.

## 1. The graph

Work in L[K][G], where G is P-generic over L[K] (P as in RAISING §2, built from the ladders of L[K]). Let
H = H(G⃗) be the pullback of SINGULAR Corollary 5.2: u < v are adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for every
i ≥ lev(u, v).

**Lemma 1.1 [PROVED; this is refereed material].** H satisfies (A), so by Theorem B there is a homomorphism
H → N_{ℵ_ω} in L[K][G].

*Proof.* The G^{(i)} lie in L[K], and their initial segments are countably chromatic there (NOTK Lemma 7.3); the
colourings persist into L[K][G]. L[K] satisfies GCH and □_{ω_n} for all n (NOTK 7.2), so P is as in RAISING and
L[K][G] has the generic □_{ℵ_ω}. Corollary 5.2 gives (A), and Theorem B gives the homomorphism. ∎

## 2. What we prove

**Theorem 4.4.** In L[K][G], χ(H) > ℵ_ω.

Then Theorem D follows (§5). The proof needs a capture principle in L[K] (§3) and a □-side argument (§4).

## 3. SCP_ω: diagonal capture in L[K] [PROVED modulo LHR `lemma1` only through NOTK 7.1–7.3]

**Lemma 3.1 (SCP_ω).** In L[K], let θ be large and regular. For every x ∈ H(θ) and every g ∈ ∏_{i≥1} ω_{i+1}
there are sets M′_ν (ν < ℵ_ω) and vectors t_ζ ∈ ∏_{i∈I_{b(ζ)}} ω_{i+1} (ζ < ℵ_ω) such that, writing
M′^{(j)} = ⋃_{ν<ω_j} M′_ν (j ≥ 1) and χ(i) = sup(M′^{(i)} ∩ ω_{i+1}):
- (a) M′^{(j)} ≺ H(θ)^{L[K]} for every j ≥ 1; x, g ∈ M′_0; the M′_ν increase; ⟨M′_η : η ≤ ν⟩ ∈ M′_{ν+1}; for
  ν ∈ B_n, |M′_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M′_ν.
- (b) For every i ≥ 1: cf χ(i) = ω_i and min C^{(i)}_{χ(i)} > g(i).
- (c) For ζ ≥ 1 and i ∈ I_{b(ζ)}: t_ζ(i) ∈ N^{(i)}_{χ(i)}.
- (d) ⟨t_ζ : ζ < λ⟩ ∈ M′^{(n+1)} for every λ < ω_{n+1}.
- (e) For every n ≥ 0, every large-min-C cofinal A ⊆ ∏_{i∈I_n} ω_{i+1} with A ∈ M′^{(n+1)} contains t_ζ for some
  ζ ∈ B_n ∖ {0}.

*Proof.* This is NOTK Lemma 7.4 run block by block: in block n the coordinates i ≤ n are "small" (handled by
answers, as Q_{<m} there) and the coordinates i > n are "fused" (as Q_{≥m} there). Coordinate i is fused during
the stages < ω_i and receives its top χ(i) at stage ω_i.

**Setting up (in L).** g ∈ L since Q adds no ω-sequences (NOTK 7.2); fix q ∈ Q deciding ġ = g and a name ẋ.
Build M_ν ≺ L_θ (ν < ℵ_ω):
- M_0 ∋ q, ẋ, g, Q, the names Ċ^{(i)}; |M_0| = ℵ_1 and ω_1 ⊆ M_0;
- M_{ν+1} = Skolem hull of M_ν ∪ {⟨M_η : η ≤ ν⟩};
- M_λ = ⋃_{ν<λ} M_ν at limits λ, except at λ = ω_n (n ≥ 1), where M_{ω_n} is the Skolem hull of
  ⋃_{ν<ω_n} M_ν ∪ ω_{n+1} ∪ {⟨M_η : η < ω_n⟩}.

So for ν ∈ B_n, |M_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M_ν. Put M^{(j)} = ⋃_{ν<ω_j} M_ν and χ(i) = sup(M^{(i)} ∩ ω_{i+1}).
Since |M_ν| ≤ ℵ_i < ℵ_{i+1} for ν < ω_i, and M_ν ∈ M_{ν+1}, the ordinals sup(M_ν ∩ ω_{i+1}) (ν < ω_i) are
< ω_{i+1} and strictly increasing; so χ(i) < ω_{i+1} and cf χ(i) = ω_i.

Write Q_{≤n} = ∏_{1≤i≤n} Q_i (trivial for n = 0) and Q_{>n} = ∏_{i>n} Q_i, so Q = Q_{≤n} × Q_{>n}. Since
|Q_{≤n}| = ℵ_{n+1} (NOTK 7.1(c)) and ω_{n+1} ⊆ M_ν for ν ∈ B_n, Q_{≤n} ⊆ M_ν for ν ∈ B_n.

**Bookkeeping.** For ξ < ℵ_ω let e_ξ be the <_L-least surjection from ω_{b(ξ)+1} onto M_ξ; e_ξ ∈ M_{ξ+1}. For
ζ ∈ B_n write ζ = ω_n + ζ′ (ζ′ = ζ if n = 0) and let π(ζ′) = (ξ, β) be Gödel pairing on ω_{n+1}, so ξ ≤ ζ′ ≤ ζ.
The task at stage ζ is e_ξ(β) when β < ω_{b(ξ)+1}, and void otherwise. As ζ runs through B_n, (ξ, β) runs through
ω_{n+1} × ω_{n+1}; so **every element of M^{(n+1)} is the task at some stage of B_n**. All choices are <_L-least,
so ⟨everything chosen at stages < λ⟩ is definable from ⟨M_η : η ≤ λ⟩ and lies in M_{λ+1}.

**The fusion.** We build, for each i ≥ 1, conditions r_ζ(i) ∈ Q_i (ζ < ω_i) with strictly increasing tops
top_ζ(i), descending in ζ, and points t_ζ(i) (ζ < ω_i, i ∈ I_{b(ζ)}) interleaved as
top_ζ(i) < t_ζ(i) < top_{ζ+1}(i). At stage ζ ∈ B_n the current condition is (r*_{≤n}, r) with r = r_ζ↾I_n ∈ Q_{>n},
where r*_{≤n} = (r*(1), …, r*(n)) consists of the coordinates already finished (below).

- **Stage 0.** r_0 = q (at all i ≥ 1). Put t_0(i) = a fresh limit above top(q)(i) and above g(i), with
  C_{t_0(i)} an ω-sequence above top(q)(i); extend, and let r_1 have tops above t_0(i).
  Stage 0 handles no task; the element of M_0 that the pairing assigns to stage 0 is skipped. This is harmless,
  since M_0 ⊆ M_1 and every element of M_1 is handled at a later stage of B_0 [referee remark].
- **Stage ζ ≥ 1, ζ ∈ B_n, starting from r = r_ζ↾I_n.** Let a be the task.
  1. If a = (D, p), D ⊆ Q dense and p ∈ Q_{≤n} with p ≤ r*_{≤n}: pick (p′, r′) ∈ D with p′ ≤ p and r′ ≤ r in
     Q_{>n}; set r := r′.
  2. If a = f ∈ ∏_{i≥1} ω_{i+1}: extend r so that top(r)(i) > f(i) for every i ∈ I_n.
  3. Put g_ζ(i) = top(r)(i) + 1 for i ∈ I_n.
  4. If a = (Ȧ, n, p), with Ȧ a name for a subset of ∏_{i∈I_n} ω_{i+1} and p ∈ Q_{≤n}, p ≤ r*_{≤n}: the set of
     conditions that either (case 1) force "no t ∈ Ȧ has t ≥ g_ζ and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all
     i ∈ I_n", or (case 2) force "ť ∈ Ȧ, ť ≥ g_ζ and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all i ∈ I_n" for a specific t,
     is dense below (p, r) and lies in M_{ζ+1}. (t ranges over L, since Q adds no ω-sequences.) Pick (p′, r′) in it
     below (p, r), record p′ as the *answer* to (Ȧ, n, p), and set r := r′. In case 2, t ∈ M_{ζ+1} by elementarity;
     extend r′ inside Q_{>n} to r″ with tops above t(i) for all i ∈ I_n. The coordinates i ∈ I_n are exactly those
     of Q_{>n}, so r″ decides C^{(i)}_{t(i)}, and (p′, r″) forces min C^{(i)}_{t(i)} > g_ζ(i): so the decided
     value satisfies it. Put t_ζ = t↾I_n and r := r″. (Tasks (Ȧ, m, p) with m ≠ n are void in block n.)
  5. If t_ζ is not yet set, let t_ζ(i) = top(r)(i) + ω with C_{t_ζ(i)} an ω-sequence above top(r)(i), for i ∈ I_n;
     extend r accordingly.
  6. Let r_{ζ+1}↾I_n ≤ r have top(r_{ζ+1})(i) > t_ζ(i) for i ∈ I_n.
- **Limit λ < ℵ_ω, λ ∈ B_n.** For i ∈ I_n let η_λ(i) = sup_{ζ<λ} top_ζ(i) = sup_{ζ<λ} t_ζ(i) (interleaving), and
  let r_λ(i) be the union of the r_ζ(i) (ζ < λ) plus the new top η_λ(i) with
  C_{η_λ(i)} = {t_ζ(i) : ζ < λ} ∪ {η_{λ′}(i) : λ′ < λ limit}.
  This is club in η_λ(i); its accumulation points are the η_{λ′}(i), where the same formula gives
  C_{η_{λ′}(i)} = C_{η_λ(i)} ∩ η_{λ′}(i); so it is coherent and r_λ(i) ∈ Q_i (exactly as in NOTK 7.4).
- **Finishing coordinate n at λ = ω_n (n ≥ 1).** r*(n) is the union of the r_ζ(n) (ζ < ω_n) plus the top χ(n)
  with C_{χ(n)} = {t_ζ(n) : ζ < ω_n} ∪ {η_{λ′}(n) : λ′ < ω_n limit}, a condition by the same argument. The top is
  χ(n): it is ≤ χ(n) because every top lies in M^{(n)}, and ≥ χ(n) because every ξ ∈ M^{(n)} ∩ ω_{n+1} occurs in
  an f-task (f(n) = ξ, 0 elsewhere) at some stage < ω_n (every element of M_ν, ν ∈ B_m, m < n, is a task in B_m).
  From block n on, coordinate n is small and is never extended by the fusion again.
- **The end.** q* = (r*(i))_{i≥1}. Then q* ≤ q.

**Verification.** Let K ∋ q* be Q-generic over L, and M′_ν = M_ν[K] = {τ^K : τ ∈ M_ν}.
- *(M^{(n+1)}, Q)-genericity, for every n.* Let D ∈ M^{(n+1)} be dense and (p″, r″) ≤ q*. Put p = p″↾[1, n];
  then p ≤ r*_{≤n} and p ∈ Q_{≤n} ⊆ M^{(n+1)}. The task (D, p) occurred at a stage ζ ∈ B_n and gave
  (p′, r′) ∈ D ∩ M^{(n+1)} with p′ ≤ p and r′ ≥ r_{ζ+1}↾I_n ≥ q*↾I_n ≥ r″↾I_n. So (p′, r″↾I_n) extends both
  (p′, r′) and (p″, r″). Hence M′^{(n+1)} = M^{(n+1)}[K] ≺ H(θ)^{L[K]}, M′^{(n+1)} ∩ Ord = M^{(n+1)} ∩ Ord, and
  so χ(i) = sup(M′^{(i)} ∩ ω_{i+1}). This gives (a), with |M′_ν| ≤ |M_ν| and ⟨M′_η : η ≤ ν⟩ ∈ M′_{ν+1} as the
  value of a name definable from ⟨M_η : η ≤ ν⟩.
- *(b).* cf χ(i) = ω_i was shown above, and min C_{χ(i)} = t_0(i) > g(i).
- *(c) N-points.* Let ζ ≥ 1 and i ∈ I_{b(ζ)}, so ζ < ω_i and t_ζ(i) ∈ C_{χ(i)}; it is not an accumulation point
  (those are the η_λ(i), and top_ζ(i) < t_ζ(i) < top_{ζ+1}(i)). The points of C_{χ(i)} below t_ζ(i) are the
  t_{ζ′}(i) (ζ′ < ζ) and the η_λ(i) (λ ≤ ζ), all ≤ top_ζ(i) < g_ζ(i); and t_0(i) is among them. So
  min C_{χ(i)} ≤ sup(C_{χ(i)} ∩ t_ζ(i)) < g_ζ(i) < min C_{t_ζ(i)} in case 2 (by the forced inequality). For a fresh
  point only min C_{t_ζ(i)} > top(r)(i) is built in; argue sup(C_{χ(i)} ∩ t_ζ(i)) ≤ top_ζ(i) ≤ top(r)(i) <
  min C_{t_ζ(i)} [referee fix]. So t_ζ(i) ∈ N^{(i)}_{χ(i)}.
- *(d).* The t_ζ lie in L and ⟨t_ζ : ζ < λ⟩ ∈ M_{λ+1} ⊆ M^{(n+1)} for λ < ω_{n+1}.
- *(e) Capture.* Let A ∈ M′^{(n+1)} be large-min-C cofinal on I_n; A = Ȧ^K for a nice name Ȧ ∈ M^{(n+1)} for a subset
  of ∏_{i∈I_n} ω_{i+1}. The set E of answers to the tasks (Ȧ, n, p) (p ≤ r*_{≤n}) is dense below r*_{≤n} in Q_{≤n}
  and lies in L. K_{≤n} is Q_{≤n}-generic over L and contains r*_{≤n}, so it contains some answer p′, given at a
  stage ζ ∈ B_n ∖ {0}. Its partner (r′, or r″ in case 2) is ≥ q*↾I_n ∈ K↾I_n, so the pair lies in K. Case 1 would
  contradict large-min-C cofinality at f = g_ζ. So case 2 held, and t_ζ ∈ A.
- *Density.* Such q* exist below every q, so one lies in K. ∎

*Differences from NOTK 7.4, checked.* (1) The small part grows with the block; every p ∈ Q_{≤n} lies in the models of
block n because ω_{n+1} ⊆ M_ν there. (2) A coordinate is never fused for more than ω_i steps, so only the explicit
limit rule is used (no strategic closure beyond it). (3) Tasks of level n are handled in block n, where the fused
coordinates are exactly I_n.

## 4. The □-side in L[K][G] [PROVED modulo LIT-ρ]

Work in L[K]; P and the relations ρ, <_i, h_v are as in NOTK §8. Fix p ⊩ "ċ: ℵ_{ω+1} → ℵ_ω".

**Level-n colour sets.** For n ≥ 0, q ≤ p, a node y ≤ γ_q and g ∈ ∏_{i∈I_n} ω_{i+1}, let U_n(q, y, g) be the set of
k < ω_n such that some r ≤ q and some v with y <_{n+1} v ≤ γ_r have min C^{(i)}_{h_v(i)} > g(i) for all i ∈ I_n and
r ⊩ ċ(v) = k. Say (r, y′, g′) ≤_n (q, y, g) if r ≤ q, y ≤_{n+1} y′ (equal or <_{n+1}) and g′ ≥ g on I_n.

**Lemma 4.1 (CS_n) [PROVED; for n ≥ 1 this is NOTK CS_m with m = n].** (r, y′, g′) ≤_n (q, y, g) implies
U_n(r, y′, g′) ⊆ U_n(q, y, g). Below every triple there is a *stable* one, (q*, y*, g*), with
U_n(r, y′, g′) = U_n(q*, y*, g*) for all (r, y′, g′) ≤_n (q*, y*, g*). We may take y* = γ_{q*}.

*Proof.* For n ≥ 1 this is NOTK CS_m verbatim, with colours restricted to k < ω_n (ċ now ranges over ℵ_ω, so
U_n ⊆ ω_n by definition; the injection argument uses only that). For n = 0 the same proof works with T_1 and chains of length ω_1:
limits λ < ω_1 use F1_m with m = 0 and D = ∅ (ladder {y_ν : ν < λ} of countable type; ρ(y_ν, y_λ) ≤
max(ν, consecutive values) < ω_1), g_λ = sup g_ν is < ω_{i+1} for i ≥ 1, and a strictly decreasing chain of subsets
of ω cannot have length ω_1. For the last clause, attach (ALIGN F3) a top z above y* with ρ(y*, z) = 0; every triple
≤_n (q′, z, g*) is ≤_n (q*, y*, g*), so (q′, z, g*) is stable with the same value. ∎

**Lemma 4.2 (the staircase) [PROVED].** There are triples (q*_n, y*_n, g*_n) (n < ω) and a condition r_ω such that:
- (q*_0, y*_0, g*_0) is ≤_0 (p, γ_p, 0) and is stable for level 0;
- (q*_{n+1}, y*_{n+1}, g*_{n+1}) ≤_{n+1} (q*_n, y*_n, g*_n↾I_{n+1}) and is stable for level n+1, and
  γ_{q*_{n+1}} > γ_{q*_n} (always apply the attach clause of 4.1, even if the triple is already stable; referee fix);
- y*_n = γ_{q*_n}, so y*_n <_{n+2} y*_{n+1};
- r_ω ≤ q*_n for all n, its top is α_0 = sup_n y*_n, and y*_n <_{n+1} α_0 for every n.

*Proof.* The triples come from Lemma 4.1 by recursion. Let r_ω = ⋃_n q*_n ∪ {(α_0, {y*_k : k < ω})}, a condition
by ALIGN F1. By the computation in ALIGN F2 (the ladder has no limit points),
ρ(y*_n, α_0) = max({n} ∪ {ρ(y*_j, y*_n) : j < n}), and by LIT-ρ (b),
ρ(y*_j, y*_n) ≤ max_{j≤k<n} ρ(y*_k, y*_{k+1}). Each ρ(y*_k, y*_{k+1}) is < ω_{k+2} ≤ ω_{n+1} for k < n. So
ρ(y*_n, α_0) < ω_{n+1}. ∎

So the stable cones of all levels contain the single node α_0, and all thresholds g*_n are fixed before any capture.
Put U*_n = U_n(q*_n, y*_n, g*_n) ⊆ ω_n and g(i) = max_{n<i} g*_n(i) for i ≥ 1.

**Lemma 4.3 (the diagonal ladder) [PROVED modulo LIT-ρ].** Let ⟨p_ν : ν < ℵ_ω⟩ be descending in P with tops
w_ν = γ_{p_ν} strictly increasing, such that (i) ρ(w_ν, w_{ν+1}) < ω_{b(ν)+1} for every ν, and (ii) at every limit
λ < ℵ_ω, p_λ = ⋃_{ν<λ} p_ν ∪ {(w_λ, {w_ν : ν < λ})}. Let α = sup_ν w_ν and r = ⋃_ν p_ν ∪ {(α, C_α)} with
C_α = {w_ν : ν < ℵ_ω}. Then:
- (a) each p_λ and r is a condition;
- (b) for every limit λ ≤ ℵ_ω (writing w_{ℵ_ω} = α) and ν < λ: ρ(w_ν, w_λ) < ω_i whenever ν < ω_i; in particular
  w_ν <_i α for ν < ω_i, and ρ(w_0, w_ν) < ω_{b(ν)+1} for all ν;
- (c) h_α(i) = sup_{ν<ω_i} h_{w_ν}(i) for every i ≥ 1;
- (d) if w_ν < u < w_{ν+1}, then ρ(u, α) ≥ ν + 1; so lev(u, α) ≥ n + 1 when ν ∈ B_n.

*Proof.*
- (a) This is the limit rule of RAISING Lemma 2.1: C_{w_λ} is club in w_λ of order type λ ≤ ℵ_ω, its accumulation
  points are the w_{λ′} (λ′ < λ limit), and C_{w_{λ′}} = {w_ν : ν < λ′} = C_{w_λ} ∩ w_{λ′}.
- (b) Walk from w_λ to w_ν (SINGULAR Lemma 5.3, definition of ρ): tp(C_{w_λ} ∩ w_ν) = ν; min(C_{w_λ} ∖ w_ν) = w_ν,
  contributing ρ(w_ν, w_ν) = 0; if ν = μ + k with μ = 0 or a limit and k < ω, the finite tail
  C_{w_λ} ∩ [η, w_ν) is {w_μ, …, w_{μ+k−1}} (empty if k = 0). So
  ρ(w_ν, w_λ) = max({ν} ∪ {ρ(w_{μ+j}, w_ν) : j < k}), and by LIT-ρ (b) each ρ(w_{μ+j}, w_ν) is at most
  max_{j≤l<k} ρ(w_{μ+l}, w_{μ+l+1}) < ω_{b(ν)+1}. If ν < ω_i then b(ν) < i, so everything is < ω_i. For
  ρ(w_0, w_ν): it is 0 at limit ν (w_0 = min C_{w_ν}), and at ν = μ + k it is ≤ max(ρ(w_0, w_μ), ρ(w_μ, w_ν)) by
  LIT-ρ (b), which is < ω_{b(ν)+1}.
- (c) By (b) and Claim 4.0(ii), pred_i(w_ν) = pred_i(α) ∩ w_ν for ν < ω_i, and ht_i(w_ν) increases strictly. If
  u <_i α and u < w_ν for some ν < ω_i, then u ∈ pred_i(w_ν). Otherwise u ≥ w_{ω_i}, so
  tp(C_α ∩ u) ≥ ω_i and ρ(u, α) ≥ ω_i, a contradiction. So pred_i(α) = ⋃_{ν<ω_i} (pred_i(w_ν) ∪ {w_ν}) and
  ht_i(α) = sup_{ν<ω_i} ht_i(w_ν).
- (d) C_α ∩ u = {w_{ν′} : ν′ ≤ ν} has type ν + 1, and ρ(u, α) ≥ tp(C_α ∩ u). If ν ≥ ω_n then ρ(u, α) ≥ ω_n, so
  lev(u, α) ≥ n + 1. ∎

**Theorem 4.4 [PROVED modulo LIT-ρ].** No condition forces ċ to be a proper colouring of H. So χ(H) > ℵ_ω in
L[K][G].

*Proof.*

**Setting up.** Take the staircase, r_ω, α_0, U*_n and g as above. Let ◁ be a well-order of H(ℵ_{ω+2})^{L[K]} and
x = (P, ċ, p, ⟨(q*_n, y*_n, g*_n, U*_n) : n < ω⟩, r_ω, ◁). Apply SCP_ω (Lemma 3.1) to x and g, getting M′_ν, t_ζ
and χ. Let X = {(n, k) : n < ω, k < ω_n} ∪ ∏_{i≥1} ω_{i+1} ⊆ H(ℵ_{ω+2}). As in NOTK §8, the ◁-least surjection
e′_ξ: ω_{b(ξ)+1} → M′_ξ ∩ X is definable from M′_ξ and ◁, so it lies in the elementary M′^{(b(ξ)+1)} (which
contains M′_ξ by SCP_ω (a)); the M′_ν themselves need not be elementary. The block-n pairing of Lemma 3.1 makes **every element of
M′^{(n+1)} ∩ X the task a_ν of some stage ν ∈ B_n.** Note (n, k) ∈ M′_ν for ν ∈ B_n, since ω_{n+1} ⊆ M′_ν.

**Fusion.** We build p_ν ∈ M′^{(b(ν)+1)} with tops w_ν, all choices ◁-least, satisfying (i) and (ii) of Lemma 4.3.
- **p_0.** Attach (ALIGN F3) to r_ω at the node α_0: a top w_0 with ρ(α_0, w_0) = 0. p_0 is definable from x, so
  p_0 ∈ M′^{(1)} (M′_0 itself need not be elementary; only p_0 ∈ M′^{(1)} is used; referee fix).
- **Stage ν ∈ B_n** (p = p_ν, w = w_ν). First, y*_n <_{n+1} w: by LIT-ρ (b) twice,
  ρ(y*_n, w) ≤ max(ρ(y*_n, α_0), ρ(α_0, w_0), ρ(w_0, w)), and the three terms are < ω_{n+1} by Lemma 4.2, by
  ρ(α_0, w_0) = 0, and by Lemma 4.3(b) applied to the part already built.
  - *Colour task a_ν = (n, k) with k ∈ U*_n.* Let A be the set of h_v↾I_n such that some r ≤ p and some v with
    w <_{n+1} v ≤ γ_r have r ⊩ ċ(v) = k. Then A ∈ M′^{(n+1)}.
    - *A is large-min-C cofinal on I_n.* Given f (extended by 0 to all i ≥ 1), raise (ALIGN F3) to q ≤ p with top
      z′, w <_1 z′ and h_{z′}(i) > f(i) for all i ≥ 1. Put g′ = max(g*_n, f) on I_n. Then
      (q, z′, g′) ≤_n (q*_n, y*_n, g*_n), because q ≤ p ≤ r_ω ≤ q*_n, y*_n <_{n+1} w <_1 z′, and g′ ≥ g*_n. By
      stability k ∈ U_n(q, z′, g′): some r ≤ q and v with z′ <_{n+1} v ≤ γ_r have min C_{h_v(i)} > g′(i) ≥ f(i)
      for i ∈ I_n and r ⊩ ċ(v) = k. Then w <_{n+1} v, and h_v(i) > h_{z′}(i) > f(i) for i ≥ n+1 by Claim 4.0(ii).
    - By SCP_ω (e), take the least ζ ∈ B_n ∖ {0} with t_ζ ∈ A, and ◁-least witnesses r, x_ν ∈ M′^{(n+1)} with
      h_{x_ν}↾I_n = t_ζ, w <_{n+1} x_ν ≤ γ_r and r ⊩ ċ(x_ν) = k. Attach (F3) to get p_{ν+1} ≤ r with top w_{ν+1}
      and ρ(x_ν, w_{ν+1}) = 0. Then w_ν < x_ν < w_{ν+1} and ρ(w_ν, w_{ν+1}) ≤ max(ρ(w_ν, x_ν), 0) < ω_{n+1}.
  - *Function task a_ν = f.* Raise (F3): p_{ν+1} ≤ p with w <_1 w_{ν+1} and h_{w_{ν+1}}(i) > f(i) for all i ≥ 1.
  - *Any other task* (including (m, k) with m ≠ n or k ∉ U*_n): attach, with ρ(w_ν, w_{ν+1}) = 0.
- **Limit λ < ℵ_ω.** p_λ as in Lemma 4.3(ii). *p_λ ∈ M′^{(b(λ)+1)}:* the stages before λ are fewer than
  ω_{b(λ)+1} and each used one t_ζ with ζ < ω_{b(λ)+1}, so they used only ⟨t_ζ : ζ < ζ*⟩ for some ζ* < ω_{b(λ)+1}
  (regularity). So ⟨p_ν : ν < λ⟩ is definable from ⟨M′_η : η ≤ λ⟩, ⟨t_ζ : ζ < ζ*⟩ and x, which lie in
  M′^{(b(λ)+1)} by SCP_ω (a), (d).
- **Top.** α and r as in Lemma 4.3.

**Heights: h_α(i) = χ(i) for every i ≥ 1.** By Lemma 4.3(c), h_α(i) = sup_{ν<ω_i} h_{w_ν}(i). For ν < ω_i,
p_ν ∈ M′^{(b(ν)+1)} ⊆ M′^{(i)}, so h_{w_ν}(i) ∈ M′^{(i)} ∩ ω_{i+1}, which is < χ(i). Conversely every
ξ ∈ M′^{(i)} ∩ ω_{i+1} gives the function task f (f(i) = ξ, 0 elsewhere), an element of M′_η for some η < ω_i,
handled at some stage of B_{b(η)}, below ω_i; after it h_{w_{ν+1}}(i) > ξ.

**α lies in every stable class.** For each n: r ≤ q*_n; y*_n <_{n+1} α, since
ρ(y*_n, α) ≤ max(ρ(y*_n, α_0), ρ(α_0, w_0), ρ(w_0, α)) and ρ(w_0, α) = 0 (w_0 = min C_α); and
min C^{(i)}_{h_α(i)} = min C^{(i)}_{χ(i)} > g(i) ≥ g*_n(i) for i ∈ I_n, by SCP_ω (b).

**Edges.** Let x_ν be captured at a stage ν ∈ B_n. By Lemma 4.3(d), lev(x_ν, α) ≥ n + 1 (trivial for n = 0). So
every i ≥ lev(x_ν, α) lies in I_n, and there h_{x_ν}(i) = t_ζ(i) ∈ N^{(i)}_{χ(i)} = N^{(i)}_{h_α(i)} (SCP_ω (c)).
So {h_{x_ν}(i), h_α(i)} ∈ G^{(i)} for every i ≥ lev(x_ν, α): {x_ν, α} is an edge of H, decided by r.

**Monochromatic edge.** Let r′ ≤ r decide ċ(α) = κ < ℵ_ω, and let n be least with κ < ω_n (ω_0 = ω). By the
stable-class facts, α witnesses κ ∈ U_n(r′, y*_n, g*_n) ⊆ U_n(q*_n, y*_n, g*_n) = U*_n. The task (n, κ) was handled
at a stage ν ∈ B_n, giving x_ν with r′ ≤ p_{ν+1} ⊩ ċ(x_ν) = κ. So r′ forces the edge {x_ν, α} to be
monochromatic. ∎

## 5. Consequences

**Theorem D [PROVED modulo LIT-ρ and LHR `lemma1`].** In L[K], χ(N_{ℵ_ω}) = ℵ_{ω+1}.

*Proof.* In L[K][G], Lemma 1.1 and Theorem 4.4 give χ(N_{ℵ_ω}) ≥ χ(H) > ℵ_ω. P adds no ℵ_ω-sequences (RAISING
2.1; GCH holds in L[K]), so by the Transfer Lemma χ^{L[K]}(N_{ℵ_ω}) ≥ χ^{L[K][G]}(N_{ℵ_ω}) > ℵ_ω. Under GCH,
N_{ℵ_ω} has 2^{ℵ_ω} = ℵ_{ω+1} vertices. ∎

**Corollary 5.1 (Row wins the label layer in L[K]) [PROVED modulo LIT-ρ, LHR `lemma1` and the ρ-characterisation of
□_η used in p1175e Lemma 8.2].** In L[K], with η = ℵ_ω, there is one fixed sequence of rows in 𝔊_η that beats every
Opponent whose replies are constant within each row; in particular no labelling strategy wins for Opponent.

*Proof.* L's □_{ℵ_ω}-sequence remains one in L[K] (clubness, coherence and order types ≤ ℵ_ω are
absolute, and Q preserves cardinals). So CI_η holds (p1175e Lemma 8.2), GCH holds, and χ(N_η) > η by Theorem D. Apply p1175e Cor 8.3(a). ∎

**Remarks.**
- The graph H of Theorem 4.4 has every initial segment H↾β (β < ℵ_{ω+1}) of chromatic number ≤ ℵ1 (SINGULAR Lemma
  5.1(c)) and χ(H) = ℵ_{ω+1}. Nothing in Theorem D is a ZFC obstruction: χ(N_η) ≤ η⁺ under GCH (the trivial bound is 2^η), and under an
  ω1-strongly compact cardinal below η, χ(N_η) ≤ 2^{ℵ0} (p1175e Prop 8.4).
- **The obstruction asked for in the task does not exist in ZFC + GCH**: in L[K], χ(A(ℵ_ω, ν)) < ℵ_ω for every
  ν < ℵ_ω (Lemma 8.5(a): χ(A(η, ν)) ≤ 2^ν), yet χ(N_{ℵ_ω}) = ℵ_{ω+1}. So "each χ(A(η, ν)) < η ⇒ χ(N_η) ≤ η" is
  false in L[K], and Row's label layer is not hopeless.
- The staircase (Lemma 4.2) is what removes the obstacle that defeats a naive "one top per level" argument: the
  threshold g*_n of level n must be below min C_{h_α(i)}, and that minimum is fixed at the first step of the
  capture ladder. Doing all stabilisations first, on an ω-sequence whose limit lies in every stable cone, fixes all
  thresholds in advance.

## 6. Referee record

**Blind referee, 1 Jan 2027 (Claude Opus 5.5, read-only, no web; given only the file paths and attack points).**
Verdict: **correct. Every PROVED item HOLDS** (Lemma 1.1, Lemma 3.1, Lemmas 4.1–4.3, Theorem 4.4, Theorem D,
Corollary 5.1), modulo LIT-ρ, LHR `lemma1` and the cited refereed inputs. No failing step.

Fixes, all applied above:
- 3.1(c), fresh points: argue via sup(C_{χ(i)} ∩ t_ζ(i)) ≤ top_ζ(i) ≤ top(r)(i) < min C_{t_ζ(i)}.
- 3.1, stage 0 handles no task: say that the skipped element is harmless.
- 3.1(e): Ȧ is a nice name.
- 4.1: "verbatim, with colours restricted to k < ω_n".
- 4.2: strictness y*_n < y*_{n+1} is not automatic; always apply the attach clause (otherwise F1 and "α_0 is a
  limit" can fail).
- 4.4: "p_0 ∈ M′_0" was unjustified (M′_0 need not be elementary); only p_0 ∈ M′^{(1)} is needed, and it holds.
- Remarks: "χ(N_η) ≤ η⁺" needs 2^η = η⁺ (GCH).

Checks the referee recorded explicitly: Q_{≤n} ⊆ M_ν for ν ∈ B_n; the block bookkeeping covers M^{(n+1)}; no hidden use
of strategic closure; top = χ(i) with cf ω_i (models discontinuous at ω_n are harmless); the staircase ρ-bounds;
level-n stability used only inside the T_{n+1}-cone above y*_n; 4.3 walk computations; h_α = χ; α in every stable
class; adjacency needed only at i ∈ I_n; the colour of α lies in U*_n ⊆ ω_n. Sanity: χ(N_η) ≤ ∏_n χ(A(η, ω_n)) ≤
ℵ_ω^{ℵ0} = ℵ_{ω+1}, so χ(N_η) > η is compatible with every χ(A(η, ν)) < η; no ZFC + GCH obstruction is known.
