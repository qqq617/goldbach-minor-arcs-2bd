import ZetaProduct

/-! Quantitative lower bound for the regularized zeta function in the needed strip. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

def zShift (m : ℕ) : ℝ := (zHeight m ^ 32)⁻¹

theorem zShift_pos {m : ℕ} (hm : 1 ≤ m) : 0 < zShift m :=
  inv_pos.mpr (pow_pos (zero_lt_one.trans_le (height_pos hm)) _)

theorem zShift_small {m : ℕ} (hR : 100 ≤ zHeight m) : zShift m ≤ 1/16 := by
  rw [zShift,←one_div]
  exact one_div_le_one_div_of_le (by norm_num) (by
    have h1 : 1 ≤ zHeight m := by linarith
    have h := pow_le_pow_right₀ h1 (by decide : 1 ≤ 32)
    rw [pow_one] at h
    linarith)

theorem far_power_arith {R x : ℝ} (hr : 100 ≤ R) (hx : 0 ≤ x)
    (h : 1 ≤ (6/(R^32)⁻¹)^3 * (17*x)^4 * (68*R)) :
    1 ≤ R^26 * x := by
  have hr0 : 0 < R := by linarith
  have hh : (6:ℝ)^3 * 17^4 * 68 ≤ R^7 :=
    le_trans (by norm_num : (6:ℝ)^3 * 17^4 * 68 ≤ 100^7)
      (pow_le_pow_left₀ (by norm_num) hr _)
  rw [div_inv_eq_mul] at h
  have h1 : 1 ≤ (R^26 * x)^4 := by
    apply h.trans
    calc
      _ = (6^3 * 17^4 * 68) * (R^97 * x^4) := by ring
      _ ≤ _ := (mul_le_mul_of_nonneg_right hh (by positivity)).trans_eq (by ring)
  exact le_of_not_gt fun hlt => h1.not_gt ((pow_lt_pow_left₀ hlt
    (by positivity) (by decide : 4 ≠ 0)).trans_eq (one_pow _))

theorem move_power_arith {R d : ℝ} (hr : 100 ≤ R) (hd : d ≤ (R^32)⁻¹) :
    R^26 * ((R^32)⁻¹ + (5*d*R^2 + (R^32)⁻¹)) ≤ 1/2 := by
  have hr0 : 0 < R := by linarith
  have h4 : (14:ℝ) ≤ R^4 := (by norm_num : (14:ℝ) ≤ 100^4).trans
    (pow_le_pow_left₀ (by norm_num) hr _)
  have h1 : 1 ≤ R^2 := one_le_pow₀ (by linarith)
  have h2 : (R^32)⁻¹ ≤ (R^32)⁻¹ * R^2 := le_mul_of_one_le_right (by positivity) h1
  have h3 := mul_le_mul_of_nonneg_right hd (sq_nonneg R)
  calc
    _ ≤ R^26 * (7 * (R^32)⁻¹ * R^2) :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    _ = 7 / R^4 := by field_simp
    _ ≤ _ := by rw [div_le_iff₀ (by positivity)]; linarith

theorem zeta_lower {m : ℕ} (hm : 1 ≤ m) (hR : 100 ≤ zHeight m)
    {u t : ℝ} (hu : 0 < u) (hu' : u ≤ zShift m)
    (he : 2*(1+2*|t|)/m ≤ zShift m) :
    1 ≤ zHeight m^27 * ‖regularZeta (vert u t)‖ := by
  let R := zHeight m
  let w := zShift m
  have hr : 100 ≤ R := hR
  have hr0 : 0 < R := by linarith
  have hw : 0 < w := zShift_pos hm
  have hw1 : w ≤ 1/16 := zShift_small hR
  have hh : w ≤ 1 := by linarith
  have he' {a b : ℝ} (ha : 0 < a) (ha' : a ≤ w) (hb : |b| ≤ 2*|t|) :
      2*‖vert a b-1‖/m ≤ w := by
    apply le_trans _ he
    exact div_le_div_of_nonneg_right (by linarith [vert_up ha.le b]) (Nat.cast_nonneg _)
  have hc : 1/2 ≤ R^26 * ‖regularZeta (vert u t)‖ := by
    by_cases ht : |t| < 1/16
    · have h0 := zApprox_one (vert_re hu t)
      have h1 := norm_sub_norm_le (1:ℂ) (regularZeta (vert u t))
      rw [norm_one,norm_sub_rev] at h1
      have h2 : 1/2 ≤ ‖regularZeta (vert u t)‖ := by
        change u ≤ w at hu'
        linarith [vert_up hu.le t]
      exact h2.trans (le_mul_of_one_le_left (norm_nonneg _) (one_le_pow₀ (by linarith)))
    have h2 : |2*t| ≤ 2*|t| := by rw [abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
    have h3 := zeta_product_lower hm (le_of_not_gt ht) hw hh ((he' hw le_rfl h2).trans hh)
    have h4 : 1 ≤ R^26 * ‖regularZeta (vert w t)‖ :=
      far_power_arith hr (norm_nonneg _) h3
    have h5 : 0 ≤ w-u := sub_nonneg.mpr hu'
    have h6 := regular_move (vert_re hu t) h5 hm
    have eq : vert u t + ((w-u:ℝ):ℂ) = vert w t := by unfold vert; push_cast; ring
    rw [eq] at h6
    have h7 : |t| ≤ 2*|t| := by linarith [abs_nonneg t]
    have h8 := h6.trans (add_le_add (he' hu hu' h7)
      (add_le_add le_rfl (he' hw le_rfl h7)))
    have h9 := (mul_le_mul_of_nonneg_left h8 (show 0 ≤ R^26 by positivity)).trans
      (move_power_arith hr (d:=w-u) (sub_le_self w hu.le))
    have ht' := norm_le_norm_sub_add (regularZeta (vert w t)) (regularZeta (vert u t))
    rw [norm_sub_rev] at ht'
    have h10 := mul_le_mul_of_nonneg_left ht' (show 0 ≤ R^26 by positivity)
    linarith only [h4,h9,h10]
  change 1 ≤ R^27 * _
  rw [show 27=26+1 by decide,pow_succ',mul_assoc]
  exact le_trans (by norm_num : (1:ℝ) ≤ 100*(1/2))
    (mul_le_mul hr hc (by norm_num) hr0.le)

end GoldbachCollab.MajorBridge
end
