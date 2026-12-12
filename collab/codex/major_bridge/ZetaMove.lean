import ZetaTrunc

/-! Explicit estimates for a short horizontal displacement away from the pole. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem norm_split_mul (a b c d : ℂ) :
    ‖a*b - c*d‖ ≤ ‖a‖*‖b-d‖ + ‖a-c‖*‖d‖ := by
  rw [show a*b-c*d = a*(b-d)+(a-c)*d by ring,←norm_mul,←norm_mul]
  exact norm_add_le ..

theorem reg_factor_le {s : ℂ} (hs : 1 < s.re) : ‖1-s⁻¹‖ ≤ 2 := by
  exact (norm_sub_le ..).trans (by rw [norm_one]; linarith [inv_le_one_z hs])

theorem approx_size {s : ℂ} (hs : 1 < s.re) {m : ℕ} (hm : 1 ≤ m) :
    ‖zApprox m s‖ ≤ 3*zHeight m := by
  rw [approx_form hs]
  apply (norm_add_le ..).trans
  rw [norm_mul,norm_mul]
  apply (add_le_add (mul_le_mul (reg_factor_le hs) (zSum_le hs m)
      (norm_nonneg _) (by norm_num))
    (mul_le_mul (inv_le_one_z hs) (zLast_le hs hm) (norm_nonneg _) zero_le_one)).trans
  linarith [height_pos hm]

theorem approx_move {s : ℂ} (hs : 1 < s.re) {d : ℝ} (hd : 0 ≤ d) {m : ℕ} (hm : 1 ≤ m) :
    ‖zApprox m s - zApprox m (s+d)‖ ≤ 5 * d * zHeight m ^ 2 := by
  have ht : 1 < (s+d).re := by simp; linarith
  have h2 : ‖(1-s⁻¹) - (1-(s+d)⁻¹)‖ ≤ d := by
    rw [sub_sub_sub_cancel_left,norm_sub_rev]
    exact inv_horiz hs hd
  rw [approx_form hs,approx_form ht,add_sub_add_comm]
  apply (norm_add_le ..).trans
  apply (add_le_add (norm_split_mul ..) (norm_split_mul ..)).trans
  apply (add_le_add (add_le_add (mul_le_mul (reg_factor_le hs) (zSum_move hs hd hm)
    (norm_nonneg _) (by norm_num)) (mul_le_mul h2 (zSum_le ht m) (norm_nonneg _) hd))
    (add_le_add (mul_le_mul (inv_le_one_z hs) (zLast_move hs hd hm) (norm_nonneg _) zero_le_one)
      (mul_le_mul (inv_horiz hs hd) (zLast_le ht hm) (norm_nonneg _) hd))).trans
  have hr := height_pos hm
  have h3 := mul_le_mul_of_nonneg_left hr hd
  have h4 := mul_le_mul_of_nonneg_left (show zHeight m ≤ zHeight m^2 by nlinarith) hd
  linarith

theorem regular_size {s : ℂ} (hs : 1 < s.re) {m : ℕ} (hm : 1 ≤ m)
    (he : 2*‖s-1‖/m ≤ 1) : ‖regularZeta s‖ ≤ 4 * zHeight m := by
  apply (norm_le_norm_sub_add (regularZeta s) (zApprox m s)).trans
  apply (add_le_add ((zApprox_bound hs hm).trans he) (approx_size hs hm)).trans
  linarith [height_pos hm]

theorem regular_move {s : ℂ} (hs : 1 < s.re) {d : ℝ} (hd : 0 ≤ d) {m : ℕ} (hm : 1 ≤ m) :
    ‖regularZeta s - regularZeta (s+d)‖ ≤
      2*‖s-1‖/m + (5*d*zHeight m^2 + 2*‖s+d-1‖/m) := by
  have ht : 1 < (s+d).re := by simp; linarith
  apply (norm_sub_le_norm_sub_add_norm_sub _ (zApprox m s) _).trans
  apply add_le_add (zApprox_bound hs hm)
  apply (norm_sub_le_norm_sub_add_norm_sub _ (zApprox m (s+d)) _).trans
  rw [norm_sub_rev (zApprox m (s+d))]
  exact add_le_add (approx_move hs hd hm) (zApprox_bound ht hm)

end GoldbachCollab.MajorBridge
end
