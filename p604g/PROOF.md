# Proofs: explicit upper bounds for the pinned-distance function of Erdős Problem #604, for every n

Notation. log is the natural logarithm. For x ≥ 2 write L = log x and s = 1/L.
f(n) is the pinned-distance function of #604 (Formal Conjectures, `Erdos604.pinnedDistinctDistances`):
the least possible value, over n-point sets A in the plane, of max_{x ∈ A} #{|x − y| : y ∈ A, y ≠ x}.
A **Löschian number** is an integer m ≥ 1 of the form a² + ab + b² with a, b ∈ ℤ, equivalently the norm
|z|² of a nonzero Eisenstein integer z ∈ Λ = ℤ + ℤω (ω = e^{2πi/3}), equivalently an integer
represented by X² + 3Y². B(x) = #{Löschian m ≤ x}; this is the function B₃(x) of Moree–te Riele [MtR].

Constants used throughout:

| symbol | value | source |
|---|---|---|
| C | C_{b₃} = 0.63890940544534388… = 2^{−1/2} 3^{−1/4} ∏_{p≡2 (3)} (1 − p^{−2})^{−1/2} | Landau; [MtR, §5]; `src/c_constant.py` gives C ∈ [0.6389094045, 0.6389094365] |
| C_-, C_+ | −log√3 ≤ H(x) ≤ 0.276 for all x ≥ 1 (H defined in §1) | [MtR, Theorem 3b] |
| c_ψ(3), x_ψ(3) | \|ψ(x;3,a) − x/2\| < 0.0003964 x/log x for x ≥ 576 470 759 | [BMOR, Theorem 1.1 and Table 1] |
| RS | ψ(x) < 1.03883 x for x > 0 | [RS, Theorem 12] |
| T*, L* | T* = exp(e³⁰), L* = log T* = e³⁰ ≈ 1.07·10¹³ | our choice |
| X₁ | 10¹¹ | our choice |

## 0. Results

**Theorem 1 (Löschian numbers, explicit).**
(i) B(x) ≤ (3/4)√(log 4) · x/√(log x) = 0.88305751… x/√(log x) for every x ≥ 2, with equality at x = 4.
(ii) B(x) ≤ 0.63894473 · x/√(log x) · (1 + 1.615/log x) for every x ≥ 2.

The leading constant in (ii) exceeds the true constant C by a factor 1 + 5.53·10⁻⁵.

**Theorem 2 (pinned distances, every n).** For every n ≥ 2,

  f(n) ≤ min(⌊n/2⌋, B(4ρ_n)) ≤ 0.70454 · n/√(log n) · (1 + 1.62/log n),

where ρ_n is the n-th smallest value of |z|² over z ∈ Λ, counted with multiplicity, and
4ρ_n ≤ X(n) := 4(√(√3 n/(2π)) + 1/√3)².

Here 0.70454 ≥ (2√3/π)·0.63894473 = 0.7045374, against the constant (2√3/π)C = 0.7044984 of the
triangular-lattice disc [BEL+20].

**Corollary 3 (thresholds).** f(n) ≤ c·n/√(log n) for all n ≥ N(c), where

| c | N(c), this work | n from the published explicit bound [MtR, Lemma] (§6) |
|---|---|---|
| 1 | 2 (every n ≥ 2) | e^{1013} |
| 0.9 | 66 | e^{2315} |
| 0.8 | 1081 | e^{9700} |
| 0.75 | 73 136 | e^{42 730} |
| 0.73 | e^{44.7} | e^{136 000} |
| 0.72 | e^{73.6} | e^{368 200} |
| 0.71 | e^{208.3} | e^{2 923 000} |
| 0.705 | e^{2459.6} | e^{3.5·10⁸} |

For c ≤ 0.75 the thresholds of the middle column are only those our method certifies; f itself may be
smaller.

What is ours: the explicit Theorems 1(ii), 2 and Corollary 3 and their proofs and checks. What is not:
the construction (Erdős 1946 for the square grid; the triangular-lattice disc and its asymptotic constant
in Balaji et al. [BEL+20]), Landau's theorem, the effective Song lemma of Moree [Mo04, Lemma 1], the
values C_± of [MtR, Theorem 3b], and the *method* of §3, which follows the proof of Moree–te Riele's
Theorem 1 (B₁ ≥ B₃) [MtR, §§7–8] step for step (step-function majorant of ψ_f, iterated improvement of D₋). Our
input is sharper: H is computed on [1, 10¹⁰], ψ_f(y)/y on 477 intervals up to 10¹⁰, and [BMOR] (not
available to [MtR]) is used beyond 10¹⁰; and we carry the argument through to B(x) itself.

## 1. Standard facts

Let 𝟙 be the indicator of the Löschian numbers. It is multiplicative: 𝟙(3^k) = 1, 𝟙(p^k) = 1 for
p ≡ 1 (mod 3), and 𝟙(p^k) = 1 or 0 for p ≡ 2 (mod 3) according as k is even or odd (Fermat–Euler; this
is the classical description of the norms of ℤ[ω]). Hence its Dirichlet series is

  F(s) = (1 − 3^{−s})^{−1} ∏_{p≡1} (1 − p^{−s})^{−1} ∏_{p≡2} (1 − p^{−2s})^{−1},

and −F′/F = Σ Λ_f(n) n^{−s} with Λ_f(3^k) = log 3, Λ_f(p^k) = log p (p ≡ 1), Λ_f(p^{2k}) = 2 log p
(p ≡ 2), and Λ_f = 0 otherwise. From −F′ = F·(−F′/F):

  (1.1) 𝟙(n) log n = Σ_{d|n} 𝟙(d) Λ_f(n/d).

Write ψ_f(y) = Σ_{n≤y} Λ_f(n), V_f(y) = Σ_{n≤y} Λ_f(n)/n, H(y) = V_f(y) − ½ log y,
μ(x) = Σ_{n≤x} 𝟙(n)/n, σ(x) = ∫₁^x μ(t) dt/t, λ(x) = Σ_{n≤x} 𝟙(n) log n.
Then ψ_f(y) = 0 for y < 3, and by (1.1)

  (1.2) λ(x) = Σ_{d≤x} 𝟙(d) ψ_f(x/d).

Comparing Λ_f with the von Mangoldt function on n ≡ 1 (mod 3):

  (1.3) ψ(y;3,1) ≤ ψ_f(y) ≤ ψ(y;3,1) + log y + ψ(√y),

since ψ_f − ψ(·;3,1) adds log 3 for each 3^k ≤ y (at most log y in total) and log p for each
p^{2k} ≤ y with p ≡ 2 (at most ψ(√y)).

**Landau's theorem** [MtR, §1 and §5]: B(x) ~ C x/√(log x). By partial summation μ(x) ~ 2C√(log x)
and σ(x) ~ (4C/3)(log x)^{3/2}.

## 2. The effective Song lemma, with regimes

**Lemma 2 (Moree).** Put Δ(x) = Σ_{d≤x} (𝟙(d)/d) H(x/d). Then

  (2.1) μ(x) log x = (3/2) σ(x) + Δ(x)  for x ≥ 1.

Let (u, v] ⊂ [1, ∞) and constants d₋ ≤ d₊ with d₋ μ(x) ≤ Δ(x) ≤ d₊ μ(x) on (u, v] and log u ≥ d₊.
Then σ(x)/(log x − d₋)^{3/2} is non-decreasing and σ(x)/(log x − d₊)^{3/2} is non-increasing on (u, v].

*Proof.* Divide (1.1) by n and sum: Σ_{n≤x} 𝟙(n) log n/n = Σ_{d≤x} (𝟙(d)/d) V_f(x/d). The left side is
∫₁^x log t dμ(t) = μ(x) log x − σ(x). On the right, V_f(x/d) = ½ log(x/d) + H(x/d) and
Σ_{d≤x} (𝟙(d)/d) log(x/d) = σ(x). This is (2.1). On (u, v] it gives
μ(x)(log x − d₊) ≤ (3/2)σ(x) ≤ μ(x)(log x − d₋). As σ′(x) = μ(x)/x for x not an integer and σ is
absolutely continuous and positive for x > 1, (log σ)′ ≥ (3/2)/(x(log x − d₋)) and
(log σ)′ ≤ (3/2)/(x(log x − d₊)), which are the two monotonicity statements. ∎

**Corollary 2a (global bounds; [Mo04, Lemma 1] with [MtR, Theorem 3b]).** Since
−log√3 ≤ H ≤ 0.276 on [1, ∞), Lemma 2 applies on (e^{0.276}, ∞) with d₋ = −log√3, d₊ = 0.276. Both
ratios tend to 4C/3, so σ(x) ≤ (4C/3)(L + log√3)^{3/2} for x > e^{0.276} and σ(x) ≥ (4C/3)(L − 0.276)^{3/2}
for x > e^{0.276}. (For 1 ≤ x ≤ e^{0.276} < 2 the first also holds: there μ = 1, σ(x) = L ≤ 0.276 <
(4C/3)(log√3)^{3/2} = 0.347.) With (2.1),

  2C (L − 0.276)^{3/2}/(L + log√3) ≤ μ(x) ≤ 2C (L + log√3)^{3/2}/(L − 0.276)  (x > e^{0.276}).

**Lemma 3 (two regimes).** Let D₊ ≥ sup_{1≤y≤T*} H(y), and suppose Δ(x) ≥ D₋′ μ(x) for x ∈ [x₀, T*] with
−log√3 ≤ D₋′ ≤ D₊. Then for x ∈ [x₀, T*] with log x > D₊,

  μ(x) ≤ 2C θ_up (L − D₋′)^{3/2}/(L − D₊),  μ(x) ≥ 2C θ_lo (L − D₊)^{3/2}/(L − D₋′),

with θ_up = ((L* + log√3)/(L* − D₋′))^{3/2} ≤ 1 + 10⁻¹⁰ and θ_lo = ((L* − 0.276)/(L* − D₊))^{3/2} ≥ 1 − 10⁻¹⁰.

*Proof.* Δ ≤ D₊ μ on [1, T*] (all arguments x/d lie in [1, T*]). By Lemma 2 on (x₀, T*],
σ(x) ≤ σ(T*)((L − D₋′)/(L* − D₋′))^{3/2} and σ(x) ≥ σ(T*)((L − D₊)/(L* − D₊))^{3/2}; insert the bounds
of Corollary 2a for σ(T*) and use (2.1). ∎

## 3. Theorem 1 for x ≥ X₁ = 10¹¹

Each step is one step of `src/tail_bound.py`, whose output is reproduced in brackets.

**Computed input** (`src/psi_f.c`, data/psi_f_1e10.txt). Thresholds T₀ = 1 < T₁ = 2 < … < T₄₇₆ < T₄₇₇ =
10¹⁰ + 1 (all integers to 100, then ⌈100·1.05^k⌉). On each [T_j, T_{j+1}) the program records
e_j = sup (ψ_f(y)/y − ½), sup H and inf H, exactly at the jump points (ψ_f is a step function, H decreases
between jumps), with Kahan-compensated double sums; the margins added below (10⁻¹⁰ to e_j, 10⁻⁹ to H)
exceed the rounding error by orders of magnitude. Results: sup_{[1,10¹⁰]} H = H(3739) = 0.1554480047…,
inf H = −log√3, H(10¹⁰) = 0.1535475, ψ_f(10¹⁰) − 10¹⁰/2 = 54 552.4. The sup at 3739 equals the value
0.1554480047272349 found by [MtR, §§7, 9], who computed H to 1.083·10¹⁰ (there it is C₊ under RH(3)).

**Step 1 (beyond 10¹⁰).** By (1.3), [BMOR] and [RS], for y ≥ 10¹⁰:
y/2 − 0.0003964 y/log y ≤ ψ_f(y) ≤ y/2 + 0.0003964 y/log y + 1.03883√y + log y. Hence ψ_f(y)/y ≤ ½ + ē for
all y > 10¹⁰ with ē = 2.7606·10⁻⁵ [ē = 2.760604e-05], and, writing
V_f(y) = V_f(Y) + ψ_f(y)/y − ψ_f(Y)/Y + ∫_Y^y ψ_f(t) dt/t² (Y = 10¹⁰) and integrating the bounds,

  0.142876 ≤ H(y) ≤ 0.164240  for 10¹⁰ ≤ y ≤ T*

(the integral contributes ±0.0003964 (log log y − log log Y) ≤ ±0.0003964 (30 − log log 10¹⁰)).
[H in [0.142876227, 0.164239119] on (1e10, T*]]

**Step 2.** D₊ := 0.164239119 ≥ sup_{[1,T*]} H. It is consistent with [MtR]: −log√3 ≤ H, D₊ < 0.276.

**Step 3 (step data).** a_j := max(½ + ē, max_{k≥j}(½ + e_k + 10⁻¹⁰)) (non-increasing),
h_j := min(0.142876227, min_{k≥j}(inf_{[T_k,T_{k+1})} H − 10⁻⁹) (non-decreasing); a₄₇₇ = ½ + ē,
h₄₇₇ = 0.142876227. Then ψ_f(y) ≤ a_j y on [T_j, ∞) and H ≥ h_j on [T_j, T*].
Let j₃ be the index with T_{j₃} = 3 and write a_(3) := a_{j₃} = sup_{y≥3} ψ_f(y)/y (+ margin); the
sup is attained at y = 19. [a_3 = 0.653953252, cf. the value 0.653954 on [3, 49) of the step function
S_{b₃} in [MtR, §8]]

**Lemma 4 (improving D₋; the iteration of [MtR, §7]).** Let x₀ ≥ 1. Suppose μ(x) ≤ 2C·u·Ush(log x) for
x ∈ [x₀, T*], with Ush(L) = (L − γ₋)^{3/2}/(L − γ₊). Suppose also that for each regime k there are
ζ_k, v_k > 0 and β₋⁽ᵏ⁾ ≤ β₊⁽ᵏ⁾ with μ(z) ≥ 2C·v_k·Losh_k(log z) for all z ∈ [e^{ζ_k}, T*], where
Losh_k(L) = (L − β₊⁽ᵏ⁾)^{3/2}/(L − β₋⁽ᵏ⁾) for L > β₊⁽ᵏ⁾ and 0 otherwise. Put ℓ_j = log T_{j+1}, and let

  r_j(x) = max(0, max over k with log x − ℓ_j ≥ ζ_k of v_k Losh_k(log x − ℓ_j)/(u Ush(log x))).

If each ratio Losh_k(L − ℓ_j)/Ush(L) is non-decreasing in L (Lemma 5), then r_j is non-decreasing on
[x₀, T*]: as x grows, the set of admissible k only grows, and each term grows. Then, for x ∈ [x₀, T*],

  Δ(x)/μ(x) ≥ h₄₇₇ − Σ_j (h_{j+1} − h_j)(1 − r_j(x₀)).

*Proof.* With h(z) = h_j on [T_j, T_{j+1}) and h = h₄₇₇ on [T₄₇₇, T*], h ≤ H on [1, T*] and
h(z) = h₄₇₇ − Σ_j (h_{j+1} − h_j) 𝟙[z < T_{j+1}]. So Δ(x) ≥ Σ_d (𝟙(d)/d) h(x/d) =
h₄₇₇ μ(x) − Σ_j (h_{j+1} − h_j)(μ(x) − μ(x/T_{j+1})). Here z = x/T_{j+1} ≤ x ≤ T*, so the lower bounds
apply, and μ(x/T_{j+1})/μ(x) ≥ r_j(x) ≥ r_j(x₀). ∎

**Lemma 5 (monotone ratio).** Let R(L) = (L − ℓ − a)^{3/2}(L − d)/((L − ℓ − b)(L − c)^{3/2}) with ℓ ≥ 0
(in Lemma 4: a = β₊⁽ᵏ⁾, b = β₋⁽ᵏ⁾, c = γ₋, d = γ₊).
If a ≥ b, a + c ≥ b + d, ℓ + a ≥ max(c, d) and (3/2)(ℓ + a − c) ≥ ℓ + b − d, then R is increasing on
L > ℓ + a.

*Proof.* (log R)′ = (3/2)(ℓ + a − c)/((L − ℓ − a)(L − c)) − (ℓ + b − d)/((L − d)(L − ℓ − b)). The first
term is ≥ 0. If ℓ + b ≤ d the second is ≤ 0 and we are done. Otherwise note
(L − d)(L − ℓ − b) − (L − ℓ − a)(L − c) = L(a + c − b − d) + d(ℓ + b) − c(ℓ + a), which is increasing in L
and at L = ℓ + a equals (a − b)(ℓ + a − d) ≥ 0. So the first denominator is at most the second, and the
last hypothesis gives (log R)′ ≥ 0. ∎ (The program asserts the four conditions for every pair used. For
pairs from the same regime, a + c − b − d = 0 exactly; the assertion allows −10⁻¹² for rounding.)

**Step 4.** Lemma 4 with x₀ = 10⁷ and the global bounds of Corollary 2a (u = 1, γ₋ = −log√3, γ₊ = 0.276;
one regime with ζ = 0, v = C_lo/C_up, β₊ = 0.276, β₋ = −log√3) gives Δ(x) ≥ 0.0030877529 μ(x) on
[10⁷, T*]. This value already includes a margin of 10⁻⁹.
**Step 5.** Lemma 3 with D₋′ = 0.0030877529 gives new bounds on [10⁷, T*] (factors 1 ± 10⁻¹⁰).
**Step 6.** Lemma 4 with x₀ = 10¹⁰, the upper bound of Step 5, and the lower bounds of Corollary 2a
(ζ = 0) and Step 5 (ζ = log 10⁷), gives Δ(x) ≥ 0.0904273944 μ(x) on [10¹⁰, T*]. By Lemma 3, on
[10¹⁰, T*],

  (3.1) μ(x) ≤ 2C(1 + 10⁻¹⁰)(L − 0.090427)^{3/2}/(L − 0.164239), μ(x) ≥ 2C(1 − 10⁻¹⁰)(L − 0.164239)^{3/2}/(L − 0.090427)

(with 0.0904273944 and 0.164239119 in full). [D-(x>=1e7) = 0.003087753 ; D-(x>=1e10) = 0.090427394,
printed to 9 decimals]

**Lemma 6 (elementary).** Let 0 < s ≤ s₁.
(a) If p, q ≥ 0 and ps₁, qs₁ < 1: (1 − ps)^{3/2}/(1 − qs) ≤ 1 + A_U s with
A_U = c₁ + s₁ max(0, c₂) + s₁² c₃, c₁ = q′ − 1.5p, c₂ = κp² − 1.5pq′, c₃ = κp²q′, κ = (3/8)(1 − ps₁)^{−1/2},
q′ = q/(1 − qs₁).
(b) If p, q ≥ 0, ps₁ ≤ 0.845 and qs₁ < 1: (1 − ps)^{3/2}/(1 − qs) ≥ 1 − m s with
m = −c₁ + s₁ max(0, −c₂) + s₁² max(0, −c₃), c₁ = q − 1.5p, c₂ = q² − 1.5pq + 0.375p²,
c₃ = 0.375p²q − 1.5pq².

*Proof.* (a) Taylor: (1 − u)^{3/2} ≤ 1 − 1.5u + (3/8)(1 − u)^{−1/2}u² for 0 ≤ u ≤ ps₁, and
1/(1 − qs) = 1 + qs/(1 − qs) ≤ 1 + q′s; multiply (all factors positive) and bound s², s³ by s₁s, s₁²s.
(b) The binomial series of (1 − u)^{3/2} has all terms after the second positive, so
(1 − u)^{3/2} ≥ 1 − 1.5u + 0.375u², which is ≥ 0 for u ≤ 0.845; and 1/(1 − qs) ≥ 1 + qs + q²s².
Multiply and drop the positive s⁴ term. ∎

**Step 7 (assembly).** Let t ≥ X₁, L = log t, s = 1/L ≤ s₁ = 1/log X₁. By (1.2), ψ_f = 0 on [0, 3) and
Step 3, writing a(y) = a_j on [T_j, T_{j+1}) and w_j = a_j − a_{j+1} ≥ 0,

  λ(t) ≤ t Σ_{d≤t/3} (𝟙(d)/d) a(t/d) = t [ a_(3) μ(t/3) − Σ_{j ≥ j₃} w_j μ(t/T_{j+1}) ].

Upper bound for μ(t/3): t/3 ≥ 10¹⁰, so (3.1) at log(t/3) = L − log 3 and Lemma 6(a) with
p = log 3 + 0.090427, q = log 3 + 0.164239 give μ(t/3) ≤ 2C(1 + 10⁻¹⁰)√L(1 + A_U s), A_U = −0.453314,
while t/3 ≤ T*. For t/3 > T* the global bound of Corollary 2a is used instead; Lemma 6(a) with
s ≤ 1/L* shows it is below the same expression, because (|A_U⁰| + |A_U|)/L* ≤ ½·10⁻¹⁰ (asserted).
Lower bounds for μ(t/T_{j+1}): by (3.1) if X₁/T_{j+1} ≥ 10¹⁰, by Step 5 if X₁/T_{j+1} ≥ 10⁷, by
Corollary 2a otherwise, each through Lemma 6(b) with p = ℓ_j + a, q = ℓ_j + b; again the switch to the
global bound past T* is covered by the factor 1 − 10⁻¹⁰ (asserted); μ ≥ 0 when Lemma 6(b) does not apply.
In fact w_j = 0 for every T_{j+1} ≤ 19, because the sup of ψ_f(y)/y over y ≥ 3 is attained at 19. So the
lower regime of (3.1) is never needed: 33 terms use the Step 5 bounds and 51 use Corollary 2a.
D₋ = 0.0904 enters only through the upper bound for μ(t/3). This gives, for every t ≥ X₁,

  λ(t) ≤ 2C t √L (κ + M/L),  2Cκ = C′ = 0.6389447279, 2CM = 0.338512 (with C = 0.63890944 here).

[kappa = 0.5000276158 ; C' = 0.6389447279 ; "M" printed = 2CM = 0.338512]

**Proposition 7.** For x ≥ X₁, B(x) ≤ C′ x/√L (1 + A/L) with A = 1.615.

*Proof.* Partial summation with λ: B(x) = J(X₁) + λ(x)/log x + ∫_{X₁}^x λ(t) dt/(t log²t), where
J(X₁) = Σ_{m≤X₁} 𝟙(m) log(X₁/m)/log X₁ ≤ 5.25336·10⁸ (sieve). Insert Step 7. Since
d/dt (t L^{−3/2}) = L^{−3/2}(1 − 1.5/L) ≥ (1 − 1.5s₁)L^{−3/2},
∫_{X₁}^x (C′L^{−3/2} + 2CM L^{−5/2}) dt ≤ φ₁ (x L^{−3/2} − X₁ L₁^{−3/2})/(1 − 1.5s₁), with
φ₁ = C′ + max(0, 2CM)s₁ = 0.652310. The constant term J(X₁) − φ₁X₁L₁^{−3/2}/(1 − 1.5s₁) = −1.86·10⁷ is
negative and is dropped. What remains is C′x/√L (1 + A/L), A = (2CM + φ₁/(1 − 1.5s₁))/C′ ≤ 1.615. ∎

[RESULT for every x >= 100000000000: B(x) <= 0.63894473 x/sqrt(log x) (1 + 1.615/log x);
check B(X1) = 13015595425 <= bound(X1) = 13505283678.1 (ratio 0.96374)]

## 4. Theorem 1 for 2 ≤ x ≤ 10¹¹

**Lemma 8.** x/√(log x) is increasing for x > e^{1/2}. x L^{−1/2}(1 + A/L) is increasing for
L > ℓ_A := (−(A − ½) + √((A − ½)² + 6A))/2; for A = 1.615, ℓ_A = 1.0958 < log 3; for A = 1.62,
ℓ_A = 1.0964 < log 3.

*Proof.* The derivative is L^{−5/2}(L² + (A − ½)L − 3A/2). ∎

`src/loschian_sieve.c` (segmented sieve: m is Löschian iff no prime p ≡ 2 (mod 3) divides m to an odd
power) lists every Löschian m ≤ 2·10⁷ and prints B(x) for every multiple x of 65 536 up to 10¹¹ and at
10¹¹. It reproduces B(2²⁰) = 189 291, B(2²¹) = 368 338, B(2²⁶) = 10 478 044 of [MtR, Table 1], and the
list agrees with a brute-force enumeration of norms up to 2·10⁶ (verifier V1). B is a step function and
both bounds of Theorem 1 increase on [3, ∞) (Lemma 8), so `src/check_theorem1.py` checks (i) and (ii) at
every Löschian m ∈ [3, 2·10⁷], checks B(c_{i+1}) ≤ bound(c_i) for consecutive checkpoints c_i above
2·10⁷, and treats [2, 3) (B = 1) by hand. Worst cases: (i) equality at x = 4; (ii) ratio 0.9495 below
2·10⁷ and 0.96374 at the top of the range. Together with Proposition 7 this proves Theorem 1.

## 5. Theorem 2

**Lemma 9 (two constructions).** (a) f(n) ≤ ⌊n/2⌋: in a regular n-gon the distances from a vertex are
2R sin(πk/n), 1 ≤ k ≤ n − 1, taking ⌊n/2⌋ values. (b) f(n) ≤ B(4ρ_n): let A be n points of Λ of
smallest modulus (ties broken arbitrarily). All have |z|² ≤ ρ_n, and for z ≠ w in A, |z − w|² is a
Löschian number ≤ (|z| + |w|)² ≤ 4ρ_n. Distinct distances give distinct squared distances, so every
point of A sees at most B(4ρ_n) distinct distances. [BEL+20] use this disc and show
B(4ρ_n) = ((2√3/π)C + o(1)) n/√(log n).

**Lemma 10 (covering).** N(ρ) := #{z ∈ Λ : |z|² ≤ ρ} ≥ (2π/√3)(√ρ − 1/√3)² for ρ ≥ 1/3. Hence
ρ_n ≤ (√(√3n/(2π)) + 1/√3)² and 4ρ_n ≤ X(n).

*Proof.* The Voronoi cells of Λ are regular hexagons of area √3/2 and circumradius 1/√3. Every point
of the disc of radius √ρ − 1/√3 lies in the cell of a lattice point z with |z| ≤ √ρ; compare areas. With
ρ = (√(√3n/(2π)) + 1/√3)² this gives N(ρ) ≥ n, i.e. ρ_n ≤ ρ. ∎ (Also checked numerically for all
ρ < 10⁶, at ρ → m⁻ for each norm m, where N is smallest relative to the bound.)

**Proof of Theorem 2** (`src/check_pinned.py`). Write c₀ = 0.70454 and A′ = 1.62. The target
c₀ n L^{−1/2}(1 + A′/L) increases for n ≥ 3 (Lemma 8).
- *n ≤ 3 627 559* (all lattice norms ≤ 10⁶ enumerated): exact ρ_n; the bound min(⌊n/2⌋, B(4ρ_n)) is
  compared with the target for each n ≤ 2000, and for each norm class (worst at the smallest n of the
  class) beyond. The largest A′ needed is 1.43925, at n = 62.
- *3 627 559 < n ≤ 90 689 305 906 = max{n : X(n) ≤ 10¹¹}*: on blocks [n_a, n_b] of relative length 2·10⁻⁶,
  f(n) ≤ B(X(n_b)) (Lemma 9(b), Lemma 10, B non-decreasing), evaluated exactly from the list or by the
  next checkpoint, against the target at n_a. All blocks pass, with A′ < 1.44.
- *n > 90 689 305 906*: X(n) = (2√3/π) n (1 + δ_n)², δ_n = √(2π/(3√3 n)) ≤ 3.65·10⁻⁶, and X(n) ≥ n.
  By Theorem 1(ii) and the decrease of L^{−1/2}(1 + A/L),
  f(n) ≤ B(X(n)) ≤ (2√3/π)·0.63894473 (1 + δ_n)² n/√(log n) (1 + 1.615/log n), and
  (1 + δ)²(1 + A/L) ≤ 1 + (A + (2δ + δ²)(L + A))/L with A + (2δ + δ²)(L + A) ≤ 1.61520 here. ∎

**Proof of Corollary 3.** The same three regions with target c n/√(log n). In the analytic region the
bound g(L) = 0.7045374 (1 + δ)²(1 + 1.615/L) decreases in n. For c ∈ {1, 0.9, 0.8, 0.75},
g < c at n = 90 689 305 907, and N(c) is one more than the last n of the computed range whose bound
exceeds c n/√(log n). For smaller c, N(c) is where g falls below c. ∎

## 6. Comparison with what was available

- Erdős (1946) proved f(n) = O(n/√(log n)) with the square grid; no constant is given.
- Balaji et al. [BEL+20] show the triangular-lattice disc gives (0.704498… + o(1)) n/√(log n) and
  conjecture this is the truth for the related problem #89; the o(1) is not made explicit.
- A Lean proof of the Formal Conjectures statement `erdos_604.variants.grid_upper_bound`
  (lefttosolve2/open-math-agents, `proofs/Erdos604.erdos_604.variants.grid_upper_bound.lean`) proves
  f(n) = O(n/√(log n)) with the square grid via `sums (8n)`. Its constant is existential;
  following the proof gives 8(1 + 4DC) with C = √(4(2ζ(2) + 1)) ≈ 4.14 and D = log 4 + 4, i.e. about
  7·10², valid eventually.
- The only explicit Landau-type estimate for B we found is [MtR, §10, Lemma (b)]:
  |B(x) − Cx/√(log x)| ≤ 8.53 x/log x for x ≥ 2. Combined with Lemma 9(b) and Lemma 10 it gives
  f(n) ≤ (2√3/π)(1 + δ_n)² n (C/√(log n) + 8.53/log n), hence f(n) ≤ c n/√(log n) only for
  √(log n) ≥ 9.406/(c − 0.70450). That is the right column of Corollary 3. For x below about
  exp(5.8·10¹⁰) Theorem 1(ii) is sharper than this two-sided estimate; beyond that the 5.5·10⁻⁵ excess in
  our leading constant dominates, and the minimum of the two bounds holds.
- Our earlier package (receipt n9d998) gave explicit sets for 39 ≤ n ≤ 138 only.

## 7. Computations and checks

`run_all.sh` rebuilds everything (about 8 minutes on one core of an Apple M4): psi_f to 10¹⁰ (must equal
data/psi_f_1e10.txt), the sieve to 10¹¹ (SHA-256 recorded in data/expected_outputs.sha256), then the
Python checks. `src/verify_independent.py` is written separately from the C code and checks:
V1 the Löschian list against brute-force norms (m ≤ 2·10⁶); V2 checkpoints against the list and MtR's
table; V3 ψ_f, V_f, H recomputed from scratch on [1, 10⁶], reproducing all 287 intervals of the psi_f
data there (max difference 5·10⁻¹³), sup H = H(3739), inf H = −log√3; V4 for 2 ≤ n ≤ 400 the actual
max pinned count of the nearest-n lattice set is ≤ B(4ρ_n) and the n-gon gives ⌊n/2⌋; V5 μ(x) from the
list lies inside the Step-5 bounds for 10⁷ ≤ x ≤ 2·10⁷, and μ(10¹¹) from the sieve lies inside them.
Negative controls (each must be rejected and is): a list with one number deleted (N1); Theorem 1(ii)
with A = 0.6 (fails at 10¹¹; N2); the bare main term Cx/√(log x) (N3); Theorem 1(i) with 0.88305 (fails
at 4; N4); Theorem 2 with A′ = 1.40 (fails at n = 62; N5); the disc bound alone at n = 20, which exceeds
20/√(log 20), so the n-gon is needed there (N6).

Floating point: B, checkpoints and the list are exact integers. ψ_f, V_f, H, J, μ are double-precision
Kahan sums; the margins (10⁻¹⁰ on e_j, 10⁻⁹ on H and D₋, relative 10⁻⁹ on constants, rounding up of
C* and A) are far larger than their rounding error. Every inequality used has slack far larger than
double-precision error: the smallest relative slacks are about 5·10⁻⁹ (the bracket for C) and
3·10⁻⁹ (rounding C′ up to C*). The one exception is the equality case x = 4 of Theorem 1(i), which is
checked in exact arithmetic (B(4) = 3).

## References

- [BEL+20] B. Balaji, M. Edwards, A. Loftin, S. McHaro, L. Phillips, A. Rice, B. Tsegaye, *Lattice
  configurations determining few distances*, Integers 20 (2020) A86; arXiv:1911.11688.
- [BMOR] M. A. Bennett, G. Martin, K. O'Bryant, A. Rechnitzer, *Explicit bounds for primes in arithmetic
  progressions*, Illinois J. Math. 62 (2018) 427–532; arXiv:1802.00085.
- [Mo04] P. Moree, *Chebyshev's bias for composite numbers with restricted prime divisors*, Math. Comp. 73
  (2004) 425–449; arXiv:math/0112100 (Lemma 1, an effective form of a theorem of Song).
- [MtR] P. Moree, H. J. J. te Riele, *The hexagonal versus the square lattice*, Math. Comp. 73 (2004)
  451–473; arXiv:math/0204332.
- [RS] J. B. Rosser, L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J.
  Math. 6 (1962) 64–94.
- P. Erdős, *On sets of distances of n points*, Amer. Math. Monthly 53 (1946) 248–250.
- E. Landau, *Über die Einteilung der positiven ganzen Zahlen in vier Klassen nach der Mindestzahl der zu
  ihrer additiven Zusammensetzung erforderlichen Quadrate*, Arch. Math. Phys. 13 (1908) 305–312.
