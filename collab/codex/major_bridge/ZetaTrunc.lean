import ZetaEuler

/-! Uniform horizontal increments for the finite Euler approximation. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

def zHeight (m : ℕ) : ℝ := 1 + Real.log (m:ℝ)
def zLast (m : ℕ) (s : ℂ) := (m:ℂ)^(1-s)

theorem height_pos {m : ℕ} (hm : 1 ≤ m) : 1 ≤ zHeight m :=
  le_add_of_nonneg_right (Real.log_nonneg (by exact_mod_cast hm))

theorem log_height {n m : ℕ} (hn : n ∈ Icc 1 m) : Real.log (n:ℝ) ≤ zHeight m :=
  (Real.log_le_log (by exact_mod_cast (mem_Icc.mp hn).1 : (0:ℝ)<n)
    (Nat.cast_le.mpr (mem_Icc.mp hn).2)).trans (le_add_of_nonneg_left zero_le_one)

theorem harmonic_height (m : ℕ) : (∑ j ∈ Icc 1 m, (j:ℝ)⁻¹) ≤ zHeight m := by
  have h := harmonic_le_one_add_log m
  rw [harmonic_eq_sum_Icc] at h
  push_cast at h
  exact h

theorem zterm_le {s : ℂ} (hs : 1 < s.re) {n : ℕ} (hn : 1 ≤ n) :
    ‖(n:ℂ)^(-s)‖ ≤ (n:ℝ)⁻¹ := by
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  rw [Complex.norm_natCast_cpow_of_pos hn,Complex.neg_re]
  exact (Real.rpow_le_rpow_of_exponent_le hn1 (neg_le_neg hs.le)).trans_eq (Real.rpow_neg_one _)

theorem zLast_le {s : ℂ} (hs : 1 < s.re) {m : ℕ} (hm : 1 ≤ m) : ‖zLast m s‖ ≤ 1 := by
  have hm1 : (1:ℝ) ≤ m := by exact_mod_cast hm
  rw [zLast,Complex.norm_natCast_cpow_of_pos hm,Complex.sub_re,Complex.one_re]
  exact (Real.rpow_le_rpow_of_exponent_le hm1 (sub_nonpos.mpr hs.le)).trans_eq (Real.rpow_zero _)

theorem zSum_le {s : ℂ} (hs : 1 < s.re) (m : ℕ) : ‖zSum m s‖ ≤ zHeight m :=
  (norm_sum_le ..).trans ((sum_le_sum fun _ hn => zterm_le hs (mem_Icc.mp hn).1).trans
    (harmonic_height _))

theorem drop_le {d : ℝ} (hd : 0 ≤ d) {n : ℕ} (hn : 1 ≤ n) :
    ‖1 - (n:ℂ)^(-(d:ℂ))‖ ≤ d * Real.log n := by
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hx := Real.log_nonneg hn1
  rw [← Complex.ofReal_natCast,← Complex.ofReal_neg,
    ← Complex.ofReal_cpow (Nat.cast_nonneg _) (-d),← Complex.ofReal_one,← Complex.ofReal_sub,
    Complex.norm_real,Real.norm_eq_abs,Real.rpow_def_of_pos (zero_lt_one.trans_le hn1)]
  have h : Real.log (n:ℝ) * (-d) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hx (neg_nonpos.mpr hd)
  rw [abs_of_nonneg (sub_nonneg.mpr (Real.exp_le_one_iff.mpr h))]
  linarith [Real.add_one_le_exp (Real.log (n:ℝ)*(-d))]

theorem moved_power {n : ℕ} (hn : 1 ≤ n) (s : ℂ) {d : ℝ} (hd : 0 ≤ d) :
    ‖(n:ℂ)^s - (n:ℂ)^(s + -(d:ℂ))‖ ≤ ‖(n:ℂ)^s‖ * (d * Real.log n) := by
  rw [Complex.cpow_add _ _ (by exact_mod_cast Nat.ne_of_gt hn : (n:ℂ) ≠ 0),
    ← mul_one_sub,norm_mul]
  exact mul_le_mul_of_nonneg_left (drop_le hd hn) (norm_nonneg _)

theorem zSum_move {s : ℂ} (hs : 1 < s.re) {d : ℝ} (hd : 0 ≤ d) {m : ℕ} (hm : 1 ≤ m) :
    ‖zSum m s - zSum m (s+d)‖ ≤ d * zHeight m ^ 2 := by
  have hh := height_pos hm
  unfold zSum
  rw [←sum_sub_distrib]
  apply (norm_sum_le ..).trans
  calc
    _ ≤ ∑ n ∈ Icc 1 m, (n:ℝ)⁻¹ * (d * zHeight m) := by
      refine sum_le_sum fun n hn => ?_
      have hn1 := (mem_Icc.mp hn).1
      rw [show -(s+(d:ℂ)) = -s + -(d:ℂ) by ring]
      apply (moved_power hn1 (-s) hd).trans
      exact mul_le_mul (zterm_le hs hn1)
        (mul_le_mul_of_nonneg_left (log_height hn) hd)
        (mul_nonneg hd (Real.log_nonneg (by exact_mod_cast hn1))) (by positivity)
    _ ≤ _ := by
      rw [←sum_mul]
      apply (mul_le_mul_of_nonneg_right (harmonic_height m) (by positivity)).trans
      exact le_of_eq (by ring)

theorem zLast_move {s : ℂ} (hs : 1 < s.re) {d : ℝ} (hd : 0 ≤ d) {m : ℕ} (hm : 1 ≤ m) :
    ‖zLast m s - zLast m (s+d)‖ ≤ d * zHeight m := by
  have hh := height_pos hm
  unfold zLast
  rw [show 1-(s+(d:ℂ)) = 1-s + -(d:ℂ) by ring]
  apply (moved_power hm (1-s) hd).trans
  apply (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (log_height (mem_Icc.mpr ⟨hm,le_rfl⟩)) hd) (norm_nonneg _)).trans
  exact mul_le_of_le_one_left (by positivity) (zLast_le hs hm)

theorem inv_le_one_z {s : ℂ} (hs : 1 < s.re) : ‖s⁻¹‖ ≤ 1 := by
  rw [norm_inv]
  exact inv_le_one_of_one_le₀ (zs_norm hs)

theorem approx_form {s : ℂ} (hs : 1 < s.re) (m : ℕ) :
    zApprox m s = (1-s⁻¹) * zSum m s + s⁻¹ * zLast m s := by
  have h := s_ne_zero hs
  unfold zApprox zLast
  field_simp

theorem inv_horiz {s : ℂ} (hs : 1 < s.re) {d : ℝ} (hd : 0 ≤ d) :
    ‖s⁻¹ - (s+d)⁻¹‖ ≤ d := by
  have ht : 1 < (s+d).re := by simp; linarith
  have h1 := s_ne_zero hs
  have h2 := s_ne_zero ht
  rw [show s⁻¹-(s+d)⁻¹ = (d:ℂ) * (s⁻¹ * (s+d)⁻¹) by field_simp; ring,
    norm_mul,norm_mul,Complex.norm_of_nonneg hd]
  exact mul_le_of_le_one_right hd ((mul_le_of_le_one_right (norm_nonneg _)
    (inv_le_one_z ht)).trans (inv_le_one_z hs))

end GoldbachCollab.MajorBridge
end
