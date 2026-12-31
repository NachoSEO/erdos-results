/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic) for this replay. Imports Mathlib only.
-/
import Mathlib

/-!
# Erdős #143 (iii) from Koukoulopoulos–Lamzouri–Lichtman, Theorem 1

KLL25 (arXiv:2502.09539), Theorem 1, as DanDaDaDanDan states it in Lean (`Erdos143.erdos_143_log_sum`):

  `(∑' α : ↑(A ∩ Set.Icc 1 x), 1 / α) / Real.log x → 0` as the real `x → ∞`.

Formal Conjectures' `erdos_143.parts.iii` asks instead, along the natural numbers `n`, for

  `(fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log n)`.

`reduction` derives the second from the first, for any `A ⊆ (1, ∞)` whose distinct points are at
distance at least 1 (the case `k = 1` of the well-separation condition):

1. *Finite sums.* The floor map is injective on `A`, so `A ∩ [1, x]` is finite, and the `tsum` over it
   is a finite sum.
2. *Comparison.* `A ∩ [0, n) ⊆ A ∩ [1, n]`, and the terms `1/x` are positive there, so
   `0 ≤ ∑ᶠ x ∈ A ∩ Iio n, 1/x ≤ ∑' α : ↑(A ∩ Icc 1 n), 1/α`.
3. *Along ℕ.* Compose Theorem 1 with `n ↦ (n : ℝ)`, divide by `log n > 0` for `n ≥ 2`, and squeeze.
4. *Little-o.* `log n ≠ 0` for `n ≥ 2`, so `=o` is the same as the ratio tending to 0.
-/

open Filter Finset
open scoped Topology

namespace Replay143Reduction

/-- If distinct points of `A ⊆ [0, ∞)` are at distance at least 1, the floor map is injective on `A`. -/
theorem floor_injOn {A : Set ℝ} (hA0 : ∀ x ∈ A, 0 ≤ x)
    (hsep : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → 1 ≤ |x - y|) : Set.InjOn (fun t : ℝ => ⌊t⌋₊) A := by
  intro a ha b hb hab
  by_contra hne
  have h1 := hsep a ha b hb hne
  have ha1 : (⌊a⌋₊ : ℝ) ≤ a := Nat.floor_le (hA0 a ha)
  have ha2 : a < (⌊a⌋₊ : ℝ) + 1 := Nat.lt_floor_add_one a
  have hb1 : (⌊b⌋₊ : ℝ) ≤ b := Nat.floor_le (hA0 b hb)
  have hb2 : b < (⌊b⌋₊ : ℝ) + 1 := Nat.lt_floor_add_one b
  have hfl : (⌊a⌋₊ : ℝ) = (⌊b⌋₊ : ℝ) := by exact_mod_cast hab
  have : |a - b| < 1 := by rw [abs_lt]; constructor <;> linarith
  linarith

/-- Step 1: `A ∩ [1, x]` is finite. -/
theorem finite_inter_Icc {A : Set ℝ} (hsep : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → 1 ≤ |x - y|) (x : ℝ) :
    (A ∩ Set.Icc 1 x).Finite := by
  have hinj : Set.InjOn (fun t : ℝ => ⌊t⌋₊) (A ∩ Set.Icc 1 x) :=
    floor_injOn (fun t ht => le_trans zero_le_one ht.2.1)
      (fun s hs t ht hst => hsep s hs.1 t ht.1 hst)
  refine Set.Finite.of_finite_image ?_ hinj
  refine (Set.finite_Iic ⌊x⌋₊).subset ?_
  rintro _ ⟨t, ht, rfl⟩
  exact Nat.floor_le_floor ht.2.2

/-- The `tsum` over a finite set of reals is its `finsum`. -/
theorem tsum_eq_finsum_mem {S : Set ℝ} (hS : S.Finite) (f : ℝ → ℝ) :
    ∑' α : ↑S, f α = ∑ᶠ x ∈ S, f x := by
  have : Finite ↑S := hS.to_subtype
  rw [tsum_eq_finsum (Set.toFinite _), finsum_set_coe_eq_finsum_mem]

/-- Step 2: the comparison, for each `n`. -/
theorem finsum_Iio_le {A : Set ℝ} (hA1 : A ⊆ Set.Ioi 1)
    (hsep : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → 1 ≤ |x - y|) (n : ℕ) :
    0 ≤ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x ∧
      ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x ≤ ∑' α : ↑(A ∩ Set.Icc (1 : ℝ) n), (1 : ℝ) / (α : ℝ) := by
  have hfin := finite_inter_Icc hsep (n : ℝ)
  have hsub : A ∩ Set.Iio (n : ℝ) ⊆ A ∩ Set.Icc 1 n :=
    fun x hx => ⟨hx.1, (hA1 hx.1).le, hx.2.le⟩
  have hfin' := hfin.subset hsub
  have hpos : ∀ x ∈ A ∩ Set.Icc (1 : ℝ) n, 0 ≤ 1 / x := fun x hx => by
    have : (1 : ℝ) ≤ x := hx.2.1
    positivity
  rw [tsum_eq_finsum_mem hfin, finsum_mem_eq_finite_toFinset_sum _ hfin',
    finsum_mem_eq_finite_toFinset_sum _ hfin]
  constructor
  · exact Finset.sum_nonneg fun x hx => hpos x (hsub ((Set.Finite.mem_toFinset hfin').mp hx))
  · refine Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_
    · intro x hx
      exact (Set.Finite.mem_toFinset hfin).mpr (hsub ((Set.Finite.mem_toFinset hfin').mp hx))
    · exact fun x hx _ => hpos x ((Set.Finite.mem_toFinset hfin).mp hx)

/-- KLL Theorem 1 (in DanDaDaDanDan's form) implies Formal Conjectures' `erdos_143.parts.iii`, for one set. -/
theorem reduction {A : Set ℝ} (hA1 : A ⊆ Set.Ioi 1)
    (hsep : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → 1 ≤ |x - y|)
    (hlog : Tendsto (fun x : ℝ => (∑' α : ↑(A ∩ Set.Icc (1 : ℝ) x), (1 : ℝ) / (α : ℝ)) / Real.log x)
      atTop (nhds 0)) :
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log n) := by
  have hlogpos : ∀ᶠ n : ℕ in atTop, 0 < Real.log n := by
    filter_upwards [eventually_ge_atTop 2] with n hn
    exact Real.log_pos (by exact_mod_cast (show 1 < n by omega))
  have hN : Tendsto (fun n : ℕ => (∑' α : ↑(A ∩ Set.Icc (1 : ℝ) (n : ℝ)), (1 : ℝ) / (α : ℝ)) / Real.log n)
      atTop (nhds 0) :=
    hlog.comp tendsto_natCast_atTop_atTop
  have hF : Tendsto (fun n : ℕ => (∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) / Real.log n) atTop (nhds 0) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hN ?_ ?_
    · filter_upwards [hlogpos] with n hn
      exact div_nonneg (finsum_Iio_le hA1 hsep n).1 hn.le
    · filter_upwards [hlogpos] with n hn
      exact div_le_div_of_nonneg_right (finsum_Iio_le hA1 hsep n).2 hn.le
  rw [Asymptotics.isLittleO_iff_tendsto']
  · exact hF
  · filter_upwards [hlogpos] with n hn h0
    exact absurd h0 hn.ne'

end Replay143Reduction
