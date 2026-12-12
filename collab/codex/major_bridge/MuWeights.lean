import MuConvolution

/-! A logarithmic moment for a single von Mangoldt factor, over a sparse divisor set. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

open ArithmeticFunction (vonMangoldt vonMangoldt_nonneg vonMangoldt_le_log vonMangoldt_sum)

def scale (n : ℕ) := Real.sqrt (Real.sqrt (L n))
def logWt (j d : ℕ) : ℝ := Real.log (d:ℝ) ^ j / d
def mangWt (j d : ℕ) : ℝ := vonMangoldt d * logWt j d

theorem scale_one (n : ℕ) : 1 ≤ scale n := by
  unfold scale
  exact Real.one_le_sqrt.mpr (Real.one_le_sqrt.mpr (one_L n))

theorem scale_four (n : ℕ) : scale n ^ 4 = L n := by
  rw [show 4 = 2*2 by decide,pow_mul,scale, Real.sq_sqrt (Real.sqrt_nonneg _),
    Real.sq_sqrt (zero_le_one.trans (one_L n))]

theorem log_nonneg_nat (d : ℕ) : 0 ≤ Real.log (d:ℝ) := by
  by_cases h : d = 0
  · simp [h]
  exact Real.log_nonneg (by exact_mod_cast Nat.one_le_iff_ne_zero.mpr h)

theorem logWt_nonneg (j d : ℕ) : 0 ≤ logWt j d :=
  div_nonneg (pow_nonneg (log_nonneg_nat d) j) (Nat.cast_nonneg _)

theorem mangWt_nonneg (j d : ℕ) : 0 ≤ mangWt j d :=
  mul_nonneg vonMangoldt_nonneg (logWt_nonneg ..)

theorem log_pow_factor {x : ℝ} (hx : 1 ≤ x) (j : ℕ) :
    Real.log x ^ j ≤ (j.factorial:ℝ) * x := by
  have h := Real.pow_div_factorial_le_exp _ (Real.log_nonneg hx) j
  rw [Real.exp_log (zero_lt_one.trans_le hx),div_le_iff₀ (by positivity),mul_comm x] at h
  exact h

theorem level_harm {R : ℝ} (hR : 1 ≤ R) :
    (∑ d ∈ Icc 1 ⌊R^16⌋₊, (d:ℝ)⁻¹) ≤ 17 * R := by
  have hr := zero_lt_one.trans_le hR
  have hp : 1 ≤ ⌊R^16⌋₊ := Nat.le_floor (one_le_pow₀ hR)
  have h := harmonic_le_one_add_log ⌊R^16⌋₊
  rw [harmonic_eq_sum_Icc] at h
  push_cast at h
  apply h.trans
  have hb := Real.log_le_log (show (0:ℝ)<⌊R^16⌋₊ by exact_mod_cast hp)
    (Nat.floor_le (show 0 ≤ R^16 by positivity))
  rw [Real.log_pow] at hb
  push_cast at hb
  linarith [Real.log_le_sub_one_of_pos hr]

theorem low_mang {R : ℝ} (hR : 1 ≤ R) {d : ℕ} (hd : 1 ≤ d)
    (hle : (d:ℝ) ≤ R^16) (j : ℕ) :
    mangWt j d ≤ (16^(j+1) * ((j+1).factorial:ℝ) * R) * (d:ℝ)⁻¹ := by
  have hd0 : (0:ℝ) < d := by exact_mod_cast hd
  have h := Real.log_le_log hd0 hle
  rw [Real.log_pow] at h
  push_cast at h
  unfold mangWt logWt
  rw [← mul_div_assoc,div_eq_mul_inv]
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  calc
    _ ≤ Real.log (d:ℝ) ^ (j+1) := by
      rw [pow_succ']
      exact mul_le_mul_of_nonneg_right vonMangoldt_le_log (pow_nonneg (log_nonneg_nat d) _)
    _ ≤ (16 * Real.log R)^(j+1) := pow_le_pow_left₀ (log_nonneg_nat d) h _
    _ ≤ _ := by
      rw [mul_pow,mul_assoc]
      exact mul_le_mul_of_nonneg_left (log_pow_factor hR _) (by positivity)

theorem high_mang {R : ℝ} (hR : 1 ≤ R) {d : ℕ} (hd : 1 ≤ d)
    (hle : R^16 ≤ (d:ℝ)) (j : ℕ) :
    mangWt j d ≤ ((2:ℝ)^j * j.factorial / R^8) * vonMangoldt d := by
  have hd0 : (0:ℝ) < d := by exact_mod_cast hd
  have hs := Real.one_le_sqrt.mpr (show (1:ℝ) ≤ d by exact_mod_cast hd)
  have hs0 := zero_lt_one.trans_le hs
  have hs1 : R^8 ≤ Real.sqrt (d:ℝ) := by
    rw [Real.le_sqrt (by positivity) hd0.le,←pow_mul]
    exact hle
  unfold mangWt logWt
  rw [mul_comm _ (vonMangoldt d)]
  apply mul_le_mul_of_nonneg_left _ vonMangoldt_nonneg
  have he : Real.log (d:ℝ) = 2 * Real.log (Real.sqrt (d:ℝ)) := by
    rw [Real.log_sqrt hd0.le]
    ring
  rw [he,mul_pow]
  apply (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (log_pow_factor hs j)
    (show (0:ℝ) ≤ 2^j by positivity)) hd0.le).trans
  rw [←mul_assoc]
  have h1 : (2:ℝ)^j * j.factorial * Real.sqrt d / d = 2^j * (j.factorial:ℝ) / Real.sqrt d := by
    rw [div_eq_div_iff hd0.ne' hs0.ne',mul_assoc,Real.mul_self_sqrt hd0.le]
  rw [h1]
  exact div_le_div_of_nonneg_left (by positivity) (by positivity) hs1

theorem mang_moment (j : ℕ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ n F : ℕ, 0 < F → Real.log F ≤ 5 * L n^2 →
    (∑ d ∈ smoothDiv F n, mangWt j d) ≤ C * scale n ^ 2 := by
  let A : ℝ := 16^(j+1) * ((j+1).factorial:ℝ)
  let B : ℝ := 2^j * (j.factorial:ℝ)
  have ha : 0 ≤ A := by unfold A; positivity
  have hb : 0 ≤ B := by unfold B; positivity
  refine ⟨17 * A + 5 * B,by positivity,fun n F hf hF => ?_⟩
  let R := scale n
  have hr : 1 ≤ R := scale_one n
  have hr0 := zero_lt_one.trans_le hr
  let S := smoothDiv F n
  let p := fun d : ℕ => (d:ℝ) ≤ R^16
  have h1 : (∑ d ∈ S with p d, mangWt j d) ≤ 17 * A * R^2 := by
    have hsub : S.filter p ⊆ Icc 1 ⌊R^16⌋₊ := by
      intro d hd
      exact mem_Icc.mpr ⟨(mem_Icc.mp (mem_filter.mp (mem_filter.mp hd).1).1).1,
        Nat.le_floor (mem_filter.mp hd).2⟩
    calc
      _ ≤ ∑ d ∈ S with p d, A * R * (d:ℝ)⁻¹ := by
        refine sum_le_sum fun d hd => low_mang hr ?_ (mem_filter.mp hd).2 j
        exact (mem_Icc.mp (hsub hd)).1
      _ ≤ _ := by
        rw [←mul_sum]
        apply (mul_le_mul_of_nonneg_left ((sum_le_sum_of_subset_of_nonneg hsub
          (fun _ _ _ => inv_nonneg.mpr (Nat.cast_nonneg _))).trans (level_harm hr)) (by positivity)).trans
        exact le_of_eq (by ring)
  have h2 : (∑ d ∈ S with ¬p d, mangWt j d) ≤ 5 * B * R^2 := by
    have hsub : S.filter (fun d => ¬p d) ⊆ F.divisors := fun _ hd =>
      Nat.mem_divisors.mpr ⟨(mem_filter.mp (mem_filter.mp hd).1).2,hf.ne'⟩
    calc
      _ ≤ ∑ d ∈ S with ¬p d, B/R^8 * vonMangoldt d := by
        refine sum_le_sum fun d hd => high_mang hr (Nat.pos_of_mem_divisors (hsub hd)) ?_ j
        exact le_of_not_ge (mem_filter.mp hd).2
      _ ≤ _ := by
        rw [←mul_sum]
        have hh : (∑ d ∈ S with ¬p d, vonMangoldt d) ≤ 5 * (R^4)^2 := by
          rw [show R^4 = L n from scale_four n]
          exact (sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => vonMangoldt_nonneg)).trans
            (vonMangoldt_sum.le.trans hF)
        apply (mul_le_mul_of_nonneg_left hh (by positivity)).trans
        calc
          _ = 5 * B := by field_simp
          _ ≤ _ := le_mul_of_one_le_right (by positivity) (one_le_pow₀ hr)
  rw [add_mul,←sum_filter_add_sum_filter_not S p]
  exact add_le_add h1 h2

#print axioms mang_moment

end GoldbachCollab.MajorBridge
end
