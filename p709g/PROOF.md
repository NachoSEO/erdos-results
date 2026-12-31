# Proofs: explicit lower bounds for f(n) in Erdős Problem #709, for every n

Notation. log is the natural logarithm. p_1 = 2 < p_2 = 3 < p_3 = 5 < … are the primes, π(x) is the
prime-counting function and θ(x) = Σ_{p ≤ x} log p. For x ≥ e put g(x) = x / log x; g is increasing on
[e, ∞).

## 0. The problem and the two readings

For a set A of n distinct integers ≥ 2 with maximum M, ask whether every block of cM consecutive integers
contains distinct multiples x_a of the a ∈ A (a | x_a, the x_a pairwise distinct). f(n) is the least
admissible c.

- **Real reading** (the main definition in Formal Conjectures, `Erdos709.f`): f(n) = inf of the real c
  such that every block of at least cM consecutive positive integers works.
- **Integer reading** (the `Works` / `IsOptimal` API of the same file): the least integer k that works.

Every bound below of the form "f(n) ≥ t + 1" holds in both readings.

## 1. Configurations and Lemma 1 (not ours)

A *configuration of depth t* is a finite list P of pairs (β_i, δ_i) of integers with pairwise distinct
steps δ_i. Its *layers* are Y_j = {β_i + jδ_i : (β_i, δ_i) ∈ P} for 0 ≤ j < t. P is *deficient* if
|Y_0| + … + |Y_{t−1}| < |P|.

**Lemma 1.** If a deficient configuration of depth t with N pairs exists, then f(n) ≥ t + 1 for every
n ≥ N, in both readings.

This is the Chinese-remainder embedding of Green and Ruzsa (arXiv:1712.02108, proof of Prop. 4.1, with
an elementary choice of coprime moduli as in La5u/erdos-709 and van Doorn–Li–Tang, arXiv:2603.28636,
Rem. 3.3); it is Lemma 1 of J. Beltran's submission 5vnp72 and of our earlier submission fm4uy7. The
proof is repeated so that this file is self-contained.

*Proof.* Let Δ = max δ_i − min δ_i, let h be the product of the primes ≤ Δ (h = 1 if Δ < 2) and let
T ≡ 1 (mod h) be large. Put m_i = T + hδ_i. If a prime p divides m_i and m_k (i ≠ k), it divides
h(δ_i − δ_k); if p | h then p | T, impossible since T ≡ 1 (mod h); otherwise p | δ_i − δ_k with
0 < |δ_i − δ_k| ≤ Δ, so p ≤ Δ and p | h, impossible. So the m_i are pairwise coprime, and the CRT gives
X with X ≡ −hβ_i (mod m_i) for all i (X may be taken positive). The multiples of m_i are
x_{i,j} = X + hβ_i + j m_i = X + jT + h(β_i + jδ_i), j ∈ ℤ. Let a = max_i x_{i,−1}, b = min_i x_{i,t}
and B = {a+1, …, b−1}. A multiple of m_i in B is some x_{i,j} with 0 ≤ j ≤ t − 1, and for fixed j these
lie in X + jT + hY_j. So B contains at most Σ_j |Y_j| < N multiples of the m_i in total, and the m_i have
no distinct multiples in B or in any sub-block of B (Hall's condition fails for the whole family).
Moreover |B| = (t+1)T − hC − 1 with C = max_i(β_i − δ_i) − min_i(β_i + tδ_i), and
M := max m_i = T + h·max δ_i, so |B| − tM → ∞ and |B|/M → t + 1 as T → ∞.

Fix n ≥ N and a real c < t + 1 (or the integer c = t). Take T so large that |B| ≥ cM and M ≥ n + 2,
and add n − N further integers from [2, M) to {m_1, …, m_N}. The maximum is still M, and a sub-block of B
of ⌈cM⌉ consecutive positive integers has no distinct multiples. So c is not admissible for n. Hence
f(n) ≥ t + 1 in both readings. ∎

## 2. Theorem 1: centred quadratic-residue configurations

For an integer Q ≥ 1 and j ∈ ℤ let

  I_Q(j) = #{ (d² + jd) mod Q : d ∈ ℤ }.

**Lemma 2.**
(a) If Q = q_1⋯q_r with pairwise coprime q_k, then I_Q(j) = Π_k I_{q_k}(j), and I_q(j) depends only on
j mod q.
(b) If q = p^a with p an odd prime, then I_q(j) = s(q), the number of squares in ℤ/q, for every j. In
particular I_p(j) = (p+1)/2.
(c) I_4(j) = 2 for every j.

*Proof.* (a) By the CRT, ℤ/Q ≅ Π ℤ/q_k, and the map d ↦ d² + jd acts coordinatewise, so its image is
the product of the coordinate images. The second claim is clear. (b) 2 is invertible mod q, and
d² + jd = (d + j·2⁻¹)² − j²·4⁻¹ in ℤ/q; d ↦ d + j·2⁻¹ is a bijection, so the image is a translate of
the set of squares. For q = p there are (p+1)/2 squares. (c) Direct check: for j = 0, 1, 2, 3 the
values of d² + jd mod 4, d = 0..3, are {0,1}, {0,2}, {0,3}, {0,2}. ∎

For 0 ≤ λ < t define the configuration P(Q, λ) of depth t by

  P(Q, λ) = { (β_d, d) : 0 ≤ d ≤ Q − 1 },  β_d = ((d² + λd) mod Q) − λd,

where "mod Q" is the least non-negative residue. It has N = Q pairs with distinct steps 0, 1, …, Q − 1.
This is the quadratic-residue configuration of Green and Ruzsa (arXiv:1712.02108, §5: starts
x_d ∈ [1, Q] with x_d ≡ d² mod Q, Q a product of odd primes), with two changes: the starts are
*centred* at the layer λ (Green and Ruzsa's count has the factor j + 1 where we have |j − λ| + 1), and the
modulus may contain prime powers, in particular 4 and 8. As in Green–Ruzsa §5, every residue d is a
step, so N = Q. (Chen–Korsky's §5 instead takes as steps the prime moduli p ∈ [v, v + D) ⊂ [n/2, n),
with Q = o(D). Henriksson takes as steps the primes d ∈ (Q/2, Q), with moduli M + d (v1 §8, v2 §6),
so about Q/(2 log Q) steps.)

**Theorem 1.** For every j with 0 ≤ j < t, |Y_j| ≤ (|j − λ| + 1)·I_Q(j). Hence, if

  S(Q, t, λ) := Σ_{j=0}^{t−1} (|j − λ| + 1)·I_Q(j) < Q,

then P(Q, λ) is deficient, and f(n) ≥ t + 1 for every n ≥ Q (both readings).

*Proof.* Fix j. The points of layer j are y_d = β_d + jd = r_d + (j − λ)d with
r_d = (d² + λd) mod Q ∈ [0, Q − 1].

*Residues.* y_d ≡ d² + λd − λd + jd = d² + jd (mod Q), so the points of Y_j lie in at most I_Q(j)
residue classes mod Q.

*Wraps.* If j ≥ λ, then 0 ≤ y_d ≤ (Q − 1) + (j − λ)(Q − 1), so Y_j lies in an interval of
(j − λ + 1)(Q − 1) + 1 ≤ (j − λ + 1)Q consecutive integers. If j < λ, then
−(λ − j)(Q − 1) ≤ y_d ≤ Q − 1, an interval of (λ − j)(Q − 1) + Q ≤ (λ − j + 1)Q integers. An interval of
at most kQ consecutive integers meets each residue class mod Q in at most k integers.

So |Y_j| ≤ (|j − λ| + 1)·I_Q(j), Σ_j |Y_j| ≤ S(Q, t, λ) < Q = N, the configuration is deficient, and
Lemma 1 applies. ∎

The quantities I_Q(j) are finite and tiny to compute (Lemma 2: a brute force over each prime-power
factor of Q). Every row of `data/table.txt` is an instance of Theorem 1, certified by the exact integer
inequality S(Q, t, λ) < Q (`src/gr709.py check-table`).

## 3. Corollary 2: primorial moduli, a formula for every t

For m ≥ 1 let

  Q_m = 4·3·5·7⋯p_m = 2·p_1p_2⋯p_m = 2e^{θ(p_m)},
  R_m = 2·Π_{i=2}^{m} (p_i + 1)/2,
  C_m = Q_m / R_m = 2·Π_{i=2}^{m} 2p_i/(p_i + 1) = 2^m·Π_{i=2}^{m} p_i/(p_i + 1),

and W(t) = ⌊t(t + 4)/4⌋.

**Corollary 2.** If W(t) < C_m, then f(n) ≥ t + 1 for every n ≥ Q_m (both readings). Consequently:

(i) for every t ≥ 1, f(n) ≥ t + 1 for all n ≥ N(t) := Q_{m(t)}, where m(t) is the least m with
C_m > ⌊t(t+4)/4⌋;

(ii) for every m ≥ 1 and every n ≥ Q_m, f(n) ≥ T_m + 1 ≥ 2√(C_m + 1) − 2, where
T_m = max{t : W(t) < C_m}.

*Proof.* By Lemma 2, I_{Q_m}(j) = 2·Π_{i=2}^{m}(p_i + 1)/2 = R_m for every j. Take λ = ⌊(t − 1)/2⌋.
Then Σ_{j<t}(|j − λ| + 1) = W(t): for t = 2s + 1 it is t + 2(1 + … + s) = t + s(s + 1) = (t² + 4t − 1)/4,
and for t = 2s it is t + (1 + … + s) + (1 + … + (s − 1)) = t + s² = (t² + 4t)/4; in both cases this is
⌊t(t + 4)/4⌋. So S(Q_m, t, λ) = W(t)·R_m < C_m·R_m = Q_m, and Theorem 1 applies. For (ii): if t ≥ 0 is
an integer with t < x_0 := 2√(C_m + 1) − 2, then (t + 2)² < 4(C_m + 1), i.e. t(t + 4)/4 < C_m, so
W(t) < C_m. The largest integer below x_0 is at least x_0 − 1, so T_m + 1 ≥ x_0. ∎

The first values (from `src/gr709.py primorial 12`):

| m | Q_m | C_m | f(n) ≥ T_m + 1 for n ≥ Q_m |
|---|---|---|---|
| 4 | 420 | 8.75 | 5 |
| 5 | 4 620 | 16.04 | 7 |
| 6 | 60 060 | 29.79 | 10 |
| 7 | 1 021 020 | 56.27 | 14 |
| 8 | 19 399 380 | 106.92 | 19 |
| 9 | 446 185 740 | 204.93 | 27 |
| 10 | 12 939 386 460 | 396.19 | 38 |
| 12 | 14 841 476 269 620 | 1494.85 | 76 |

## 4. Corollary 3: a closed form for every n ≥ 420

**Corollary 3.** For every integer n ≥ 420,

  f(n) > exp( 0.3465 · log n / log log n )   (both readings).

More precisely, the integer lower bound K(n) = T_m + 1 of Corollary 2 (m maximal with Q_m ≤ n) satisfies
K(n) > exp(0.3465·g(log n)).

The proof uses three explicit prime bounds: x/log x < π(x) < 1.25506·x/log x for x ≥ 17 (Rosser and
Schoenfeld, Illinois J. Math. 6 (1962), 64–94, Cor. 1), and θ(x) ≤ (1 + ε)x for all x ≥ 0 with
ε = 1.93378·10⁻⁸ (Broadbent, Kadiri, Lumley, Ng and Wilk, "Sharper bounds for the Chebyshev function
θ(x)", arXiv:2002.11068, Corollary 2.1). With Rosser–Schoenfeld's older
θ(x) < 1.01624x in place of the last bound, the same proof works with 0.34 in place of 0.3465.

*Proof.* Put c = 0.3465 and L_k = log Q_k = log 2 + θ(p_k). Let n ≥ 420 = Q_4 and let m ≥ 4 be maximal
with Q_m ≤ n, so n < Q_{m+1} and log n < L_{m+1}. Since log n > e and g is increasing on [e, ∞),
g(log n) < g(L_{m+1}). By Corollary 2(ii), f(n) ≥ K(n) = T_m + 1 ≥ 2√(C_m + 1) − 2. So it suffices to
prove, for every m ≥ 4,

  (★)  2√(C_m + 1) − 2 ≥ exp(c·g(L_{m+1})).

Let x = p_{m+1}.

*Finite part: x < 10^7.* `src/closed_form.py` checks (★) for every m with 4 ≤ m ≤ 664 578 (that is,
every m ≥ 4 with p_{m+1} < 10^7). It sums logarithms with compensated summation (accumulated error far
below 10⁻⁸) and requires a margin of 10⁻⁶ in log form; the smallest margin found is 0.0748, at m = 4.

*Tail: x ≥ 10^7.* Since C_m ≥ 16/9, 2√(C_m + 1) − 2 ≥ √C_m (equivalent to 3C_m ≥ 4√C_m). Also
log C_m = m log 2 − Σ_{i=2}^{m} log(1 + 1/p_i) ≥ m log 2 − S(x), where S(y) = Σ_{3 ≤ p ≤ y} 1/p,
and m = π(x) − 1 ≥ x/log x − 1. Hence

  log(2√(C_m + 1) − 2) ≥ ½ log C_m ≥ (log 2/2)·x/log x − (log 2)/2 − S(x)/2.

On the other side, L_{m+1} = log 2 + θ(x) ≤ U := (1 + ε)x + log 2, and g(L_{m+1}) ≤ g(U) = U/log U < U/log x
because U > x. Hence (★) follows from F(x) ≥ 0, where

  F(x) = a·x/log x − (log 2)/2 − S(x)/2 − c·(log 2)/log x,  a = (log 2)/2 − (1 + ε)·c = 7.358…·10⁻⁵.

To bound S(x) for x > X_0 = 10^7, use partial summation and π(u) < 1.25506·u/log u:

  Σ_{X_0 < p ≤ x} 1/p = π(x)/x − π(X_0)/X_0 + ∫_{X_0}^{x} π(u)/u² du
                     ≤ 1.25506/log x + 1.25506·log(log x / log X_0),

and S(X_0) = 2.5414493… is computed by `src/closed_form.py`. Write F⁺(x) for F(x) with S(x) replaced
by this upper bound S(X_0) + 1.25506/log x + 1.25506·log(log x/log X_0); then F ≥ F⁺, and
F⁺(10^7) = 43.98… > 0. For x ≥ 10^7,

  (F⁺)′(x) = a(log x − 1)/log² x + (0.62753 + c·log 2)/(x log² x) − 0.62753/(x log x)
           ≥ (1/log x)·[a(1 − 1/log x) − 0.62753/x] > 0,

since a(1 − 1/log x) ≥ 6.9·10⁻⁵ and 0.62753/x < 10⁻⁷. So F⁺ is increasing on [10^7, ∞) and
F(x) ≥ F⁺(x) ≥ F⁺(10^7) > 0. ∎

**Corollary 4 (a closed form for N(t)).** For every integer t ≥ 46, f(n) ≥ t + 1 for every
n ≥ t^{8 log log t} (both readings).

*Proof.* Put u = log t ≥ 3.8286 and v = log u ≥ 1.3425, and let log n ≥ 8uv (so n ≥ e^{41.1} > 420).
Then c·g(log n) ≥ c·g(8uv) = 2.772uv/(log 8 + v + log v) ≥ u, because 1.772v − log v is increasing for
v > 0.565 and equals 2.0844 > log 8 = 2.0794 at v = log log 46 = 1.3425. By Corollary 3 (its integer form),
K(n) > exp(c·g(log n)) ≥ e^u = t, so the integer K(n) is at least t + 1, and f(n) ≥ K(n). ∎

## 5. Remarks

- *Asymptotics (not new).* Corollary 2 gives f(n) ≥ exp(((log 2)/2 + o(1))·log n/log log n), the order
  and constant of Chen–Korsky (arXiv:2607.26450, Thm. 1.3, for #711; transferred to #709 by
  F(n) ≤ n·f(n−1) + 1) and of the direct construction in A. Henriksson's preprint (Zenodo concept DOI
  10.5281/zenodo.24964305: v1 of 8 Dec 2026, §8; v2 25776147 of 29/30 Dec, §6). Those arguments are not
  explicit (o(1) terms, "for large u", Mertens' estimate with an unspecified constant). The point here is
  the explicit form for every n and every t.
- *Other explicit bounds.* Star Fleet Math's Lean-verified bound (accepted 14 Jul 2026, integer reading)
  gives f(n) ≥ c + 1 whenever (c + 2)^{c+1} ≤ n. It is explicit for all n, but of order
  log n/log log n: for f(n) ≥ t + 1 it needs n ≥ (t + 2)^{t+1}, against t^{8 log log t} in Corollary 4
  (e.g. 12^11 ≈ 7.4·10^11 against 138 600 from the table for f ≥ 11).
- *Computed, sharper constant in a huge range.* The finite check of Corollary 3 also shows
  log K(n) ≥ 0.3654·g(L_{m+1}) for all m in its range, so f(n) > exp(((log 2)/2)·log n/log log n) for every
  n with 420 ≤ n < Q_{664 579} = 2·Π_{p < 10^7} p (about e^{10^7}). This is a computation, not a proof for
  all n.
- *The loss.* The factor (|j − λ| + 1) counts how often the integer points of a layer wrap around ℤ/Q.
  Centring at λ = ⌊(t − 1)/2⌋ halves Green–Ruzsa's factor (j + 1); the total wrap factor
  W(t) ≈ t²/4 is why the exponent constant is (log 2)/2 and not log 2.
