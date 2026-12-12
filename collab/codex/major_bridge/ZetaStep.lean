import Mathlib.NumberTheory.LSeries.Nonvanishing
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring

/-! The elementary Euler approximation, proved by the mean value inequality twice. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem s_ne_zero {s : ℂ} (hs : 1 < s.re) : s ≠ 0 := by
  intro h; norm_num [h] at hs

theorem s_ne_one {s : ℂ} (hs : 1 < s.re) : s ≠ 1 := by
  intro h; simp [h] at hs

theorem zs_norm {s : ℂ} (hs : 1 < s.re) : 1 ≤ ‖s‖ := hs.le.trans (Complex.re_le_norm _)

theorem one_step_variation {s : ℂ} (hs : 1 < s.re) {r a : ℝ}
    (hr : 1 ≤ r) (ha : r ≤ a) (hb : a ≤ r+1) :
    ‖((r+1:ℝ):ℂ)^(-s) - (a:ℂ)^(-s)‖ ≤ ‖s‖/r^2 := by
  have hd (x : ℝ) (hx : x ∈ Set.Icc a (r+1)) :
      HasDerivWithinAt (fun t : ℝ => (t:ℂ)^(-s)) (-s * (x:ℂ)^(-s-1))
        (Set.Icc a (r+1)) x :=
    (hasDerivAt_ofReal_cpow_const (ne_of_gt (zero_lt_one.trans_le (hr.trans (ha.trans hx.1))))
      (neg_ne_zero.mpr (s_ne_zero hs))).hasDerivWithinAt
  have bound (x : ℝ) (hx : x ∈ Set.Ico a (r+1)) :
      ‖-s * (x:ℂ)^(-s-1)‖ ≤ ‖s‖/r^2 := by
    have hx1 := hr.trans (ha.trans hx.1)
    rw [norm_mul,norm_neg,Complex.norm_cpow_eq_rpow_re_of_pos (zero_lt_one.trans_le hx1),
      Complex.sub_re,Complex.neg_re,Complex.one_re,div_eq_mul_inv]
    apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
    apply (Real.rpow_le_rpow_of_exponent_le hx1 (show -s.re-1 ≤ -(2:ℝ) by linarith)).trans
    rw [Real.rpow_neg (zero_le_one.trans hx1),Real.rpow_two]
    exact inv_anti₀ (by positivity) (pow_le_pow_left₀ (by positivity) (ha.trans hx.1) 2)
  have hh := norm_image_sub_le_of_norm_deriv_le_segment' hd bound (r+1) ⟨hb,le_rfl⟩
  exact hh.trans (mul_le_of_le_one_right (by positivity) (by linarith))

theorem euler_step {s : ℂ} (hs : 1 < s.re) {r : ℝ} (hr : 1 ≤ r) :
    ‖((r+1:ℝ):ℂ)^(1-s) - (r:ℂ)^(1-s) + (s-1)*((r+1:ℝ):ℂ)^(-s)‖ ≤
      ‖s-1‖ * (‖s‖/r^2) := by
  let b := ((r+1:ℝ):ℂ)^(-s)
  let f := fun x : ℝ => (x:ℂ)^(1-s) - (x:ℂ)*((1-s)*b)
  let g := fun x : ℝ => (1-s) * ((x:ℂ)^(-s) - b)
  have hd (x : ℝ) (hx : x ∈ Set.Icc r (r+1)) :
      HasDerivWithinAt f (g x) (Set.Icc r (r+1)) x := by
    have h1 := hasDerivAt_ofReal_cpow_const (zero_lt_one.trans_le (hr.trans hx.1)).ne'
      (sub_ne_zero.mpr (s_ne_one hs).symm)
    have h2 : HasDerivAt (fun t : ℝ => (t:ℂ)) 1 x := by
      simpa using! (Complex.ofRealCLM.hasDerivAt (x:=x))
    have h3 := h1.sub (h2.mul_const ((1-s)*b))
    rw [show (1:ℂ)-s-1 = -s by ring,one_mul,←mul_sub] at h3
    exact h3.hasDerivWithinAt
  have hg (x : ℝ) (hx : x ∈ Set.Ico r (r+1)) :
      ‖g x‖ ≤ ‖s-1‖ * (‖s‖/r^2) := by
    unfold g
    rw [norm_mul,norm_sub_rev (1:ℂ) s,norm_sub_rev _ b]
    exact mul_le_mul_of_nonneg_left (one_step_variation hs hr hx.1 hx.2.le) (norm_nonneg _)
  have h := norm_image_sub_le_of_norm_deriv_le_segment' hd hg (r+1) ⟨by linarith,le_rfl⟩
  rw [add_sub_cancel_left,mul_one] at h
  apply le_trans _ h
  apply le_of_eq
  congr 1
  unfold f b
  push_cast
  ring

end GoldbachCollab.MajorBridge
end
